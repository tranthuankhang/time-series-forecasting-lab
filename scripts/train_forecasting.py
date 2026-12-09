"""Train either forecaster and select its checkpoint by validation MSE."""

import argparse
import hashlib
import math
import os
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from sklearn.preprocessing import StandardScaler
from torch.utils.data import DataLoader

from forecast_models import UPSTREAM, make_model

ROOT = UPSTREAM.parent
CHECKPOINTS = ROOT / "outputs" / "benchmark-34"
MODELS = ("DLinear", "SparseConvBypass")
SEED = 2021
BATCH = 32
MAX_EPOCHS = 10
PATIENCE = 3
LR = 0.005


@dataclass(frozen=True)
class DatasetSpec:
    filename: str
    frequency: str
    period: int = 24
    bypass: int = 48
    lookback: int = 336
    horizon: int = 96
    ett_factor: int = 0
    train_stride: int = 1


DATASETS = {
    "ETTh1": DatasetSpec("ETTh1.csv", "1 giờ", ett_factor=1),
    "ETTh2": DatasetSpec("ETTh2.csv", "1 giờ", ett_factor=1),
    "ETTm1": DatasetSpec("ETTm1.csv", "15 phút", 96, 192, ett_factor=4),
    "ETTm2": DatasetSpec("ETTm2.csv", "15 phút", 96, 192, ett_factor=4),
    "Electricity": DatasetSpec("electricity.csv", "1 giờ", train_stride=24),
    "Traffic": DatasetSpec("traffic.csv", "1 giờ", train_stride=24),
    "Weather": DatasetSpec("weather.csv", "10 phút", 144, 288),
    "Exchange": DatasetSpec("exchange_rate.csv", "1 ngày"),
    "ILI": DatasetSpec("national_illness.csv", "1 tuần", lookback=104, horizon=24),
}


def load_data(name):
    splits, info, _ = load_dataset(name, DATASETS[name])
    return splits, info


def load_dataset(name, spec):
    path = UPSTREAM / "dataset" / spec.filename
    frame = pd.read_csv(path)
    dates = pd.to_datetime(frame.pop("date"))
    if not dates.is_monotonic_increasing:
        raise ValueError(f"{name}: CSV dates must be in chronological order")
    n = len(frame)
    if spec.ett_factor:
        month = 30 * 24 * spec.ett_factor
        ends = (12 * month, 16 * month, 20 * month)
    else:
        ends = (int(n * 0.7), n - int(n * 0.2), n)
    if ends[-1] > n:
        raise ValueError(f"{name}: incomplete CSV")
    for boundary in ends[:2]:
        if dates.iloc[boundary - 1] >= dates.iloc[boundary]:
            raise ValueError(f"{name}: timestamp shared across split boundary")
    raw = frame.iloc[:ends[-1]].to_numpy(dtype=np.float64)
    if not np.isfinite(raw).all():
        raise ValueError(f"{name}: missing or infinite observation")
    scaler = StandardScaler().fit(raw[:ends[0]])
    values = torch.from_numpy(np.ascontiguousarray(scaler.transform(raw), dtype=np.float32))
    length = spec.lookback + spec.horizon
    starts = (0, ends[0], ends[1])
    splits = {}
    intervals = {}
    for label, start, end in zip(("train", "val", "test"), starts, ends):
        first = 0 if label == "train" else start - spec.lookback
        splits[label] = values[first:end].unfold(0, length, 1).transpose(1, 2)
        intervals[label] = [str(dates.iloc[start]), str(dates.iloc[end - 1])]
    info = dict(dataset=name, spec=asdict(spec), csv_rows=n, channels=values.shape[1],
                sha256=hashlib.sha256(path.read_bytes()).hexdigest(), intervals=intervals,
                rows=[end - start for start, end in zip(starts, ends)],
                windows={key: len(value) for key, value in splits.items()})
    return splits, info, scaler


def batches(windows, size, shuffle=False, generator=None):
    return DataLoader(windows, batch_size=size, shuffle=shuffle, generator=generator,
                      drop_last=False)


@torch.inference_mode()
def evaluate(model, windows, spec, *, pm25_scale=None):
    model.eval()
    squared = absolute = pm25_absolute = 0.0
    elements = 0
    # Limit activation memory for the 321- and 862-channel panels.
    size = min(BATCH, max(1, 1024 // windows.shape[-1]))
    for batch in batches(windows, size):
        error = (model(batch[:, :spec.lookback]) - batch[:, spec.lookback:]).double()
        squared += error.square().sum().item()
        absolute += error.abs().sum().item()
        if pm25_scale is not None:
            pm25_absolute += error[..., -1].abs().sum().item()
        elements += error.numel()
    metrics = dict(mse=squared / elements, mae=absolute / elements, elements=elements)
    if pm25_scale is not None:
        # The mean cancels when inverse-transforming a prediction error.
        metrics["pm25_mae_ug_m3"] = pm25_absolute * pm25_scale / (len(windows) * spec.horizon)
    return metrics


def checkpoint_path(name, model_name):
    return CHECKPOINTS / name / (model_name + ".pt")


def train(name, model_name, splits, info, *, spec=None, path=None, seed=SEED):
    if seed != SEED and path is None:
        raise ValueError("Use a separate checkpoint path for additional seeds")
    if spec is None:
        spec = DATASETS[name]
    torch.manual_seed(seed)
    generator = torch.Generator().manual_seed(seed)
    model = make_model(model_name, spec, info["channels"])
    optimizer = torch.optim.Adam(model.parameters(), lr=LR)
    best = math.inf
    best_epoch = 0
    history = []
    for epoch in range(1, MAX_EPOCHS + 1):
        model.train()
        optimizer.param_groups[0]["lr"] = LR * 0.5 ** (epoch - 1)
        # Rotate the daily origin on wide panels; both models see identical windows.
        offset = ((epoch - 1) * 7) % spec.train_stride
        selected = splits["train"][offset::spec.train_stride]
        started = time.perf_counter()
        for batch in batches(selected, BATCH, shuffle=True, generator=generator):
            optimizer.zero_grad()
            target = batch[:, spec.lookback:]
            # Weights are shared across channels. Accumulation preserves one update per batch.
            width = max(1, 768 // len(batch))
            for part in batch.split(width, dim=2):
                pred = model(part[:, :spec.lookback])
                loss = (pred - part[:, spec.lookback:]).square().sum() / target.numel()
                loss.backward()
            optimizer.step()
        seconds = time.perf_counter() - started
        val = evaluate(model, splits["val"], spec)
        if not math.isfinite(val["mse"]):
            raise ValueError(f"{name}/{model_name}: non-finite validation metric")
        history.append(dict(epoch=epoch, samples=len(selected), seconds=seconds, val=val))
        print(f"{name} {model_name} epoch {epoch}: val MSE {val['mse']:.6f}", flush=True)
        if val["mse"] < best:
            best, best_epoch = val["mse"], epoch
            weights = {key: value.detach().clone() for key, value in model.state_dict().items()}
        if epoch - best_epoch >= PATIENCE:
            break
    if path is None:
        path = checkpoint_path(name, model_name)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{os.getpid()}.tmp")
    torch.save(dict(model=model_name, data=info, seed=seed, best_epoch=best_epoch,
                    history=history, weights=weights), tmp)
    tmp.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=DATASETS, default=list(DATASETS))
    parser.add_argument("--models", nargs="+", choices=MODELS, default=MODELS)
    parser.add_argument("--threads", type=int, help="Override the per-dataset CPU thread count")
    args = parser.parse_args()
    if args.threads is not None and args.threads < 1:
        parser.error("--threads must be positive")
    for name in args.datasets:
        default_threads = 3 if name in ("Traffic", "Electricity", "Weather") else 2
        torch.set_num_threads(args.threads or default_threads)
        splits, info = load_data(name)
        for model_name in args.models:
            train(name, model_name, splits, info)


if __name__ == "__main__":
    main()
