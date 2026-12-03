"""Run the 16 CPU configurations in the §3.4 pilot from the repository root."""

import hashlib
import json
import platform
import random
import subprocess
import sys
from copy import deepcopy
from pathlib import Path
from time import perf_counter

import numpy as np
import pandas as pd
import torch
from torch import nn
from torch.utils.data import DataLoader

if __package__:
    from . import pilot_models_34 as models
else:
    import pilot_models_34 as models

from data_provider.data_loader import Dataset_Custom, Dataset_ETT_hour


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs/implementation"
DATA_ROOT = models.UPSTREAM / "dataset"
SEED = 2021
BATCH_SIZE = 32
LEARNING_RATE = 0.005
MAX_EPOCHS = 10
PATIENCE = 3
CPU_THREADS = 1
WARMUP = 50
LATENCY_REPEATS = 500

DATASETS = {
    "Hanoi": (Dataset_Custom, "hanoi_air_quality.csv", "pm2_5"),
    "ETTh1": (Dataset_ETT_hour, "ETTh1.csv", "OT"),
    "ETTh2": (Dataset_ETT_hour, "ETTh2.csv", "OT"),
}
MODELS = {
    "A": models.DLinearBaseline,
    "B": models.SparseDLinear24h,
    "C": models.AnchoredLowRankResidual,
    "D": models.AnchoredLowRankGatedCycle,
    "E": models.EMALowRank,
    "F": models.AnchoredLowRankGatedCycle,
}


def load_dataset(name):
    loader, filename, target = DATASETS[name]
    path = DATA_ROOT / filename
    # Calendar features stay unused. timeenc=1 also supports modern pandas.
    splits = {
        flag: loader(root_path=DATA_ROOT, data_path=filename, flag=flag, target=target,
                     features="M", size=(models.SEQ_LEN, 0, models.PRED_LEN), timeenc=1)
        for flag in ("train", "val", "test")
    }
    frame = pd.read_csv(path)
    channels = frame.columns.drop("date").tolist()
    if len(channels) != models.CHANNELS or channels[-1] != target:
        raise ValueError(f"Unexpected column order in {filename}: {channels}")

    metadata = {
        "filename": filename,
        "loader": "custom" if name == "Hanoi" else name,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "channels": channels,
        "split_rows": {flag: len(split.data_y) - (models.SEQ_LEN if flag != "train" else 0)
                       for flag, split in splits.items()},
        "windows": {flag: len(split) for flag, split in splits.items()},
        "scaler_mean": splits["train"].scaler.mean_.tolist(),
        "scaler_scale": splits["train"].scaler.scale_.tolist(),
    }
    tail_loss = None
    if name == "Hanoi":
        raw_pm25 = frame[target].to_numpy()
        threshold = float(np.quantile(raw_pm25[:metadata["split_rows"]["train"]], 0.9))
        mean, scale = metadata["scaler_mean"][-1], metadata["scaler_scale"][-1]
        tail_loss = models.TailWeightedMSELoss(threshold, mean, scale)
        threshold_z = tail_loss.threshold_z
        standardized = (raw_pm25 - mean) / scale
        for values in (standardized, standardized.astype(np.float32)):
            if not np.array_equal(values >= threshold_z, raw_pm25 >= threshold):
                raise ValueError("PM2.5 tail classification changed under standardization")
        metadata["pm25_p90_train"] = threshold
    return splits, metadata, tail_loss


def collate_windows(batch):
    x, y, _, _ = zip(*batch)
    return (torch.from_numpy(np.stack(x, dtype=np.float32)),
            torch.from_numpy(np.stack(y)))


def batches(split, *, training=False):
    return DataLoader(
        split, batch_size=BATCH_SIZE, shuffle=training, drop_last=training,
        num_workers=0, collate_fn=collate_windows,
        generator=torch.Generator().manual_seed(SEED),
    )


@torch.inference_mode()
def evaluate(model, loader, *, test=False, pm25=None):
    model.eval()
    squared = torch.zeros((models.PRED_LEN, models.CHANNELS), dtype=torch.float64)
    absolute = torch.zeros_like(squared)
    windows = tail_count = 0
    tail_signed = tail_absolute = 0.0
    for x, y in loader:
        error = model(x) - y
        squared += error.square().sum(dim=0)
        windows += len(x)
        if test:
            absolute += error.abs().sum(dim=0)
        if pm25 is not None:
            scale, threshold_z = pm25
            tail_error = error[..., -1][y[..., -1] >= threshold_z] * scale
            tail_count += tail_error.numel()
            tail_signed += tail_error.sum().item()
            tail_absolute += tail_error.abs().sum().item()

    mse = squared / windows
    metrics = {"mse_z": mse.mean().item()}
    if test:
        mae = absolute / windows
        metrics.update(
            mae_z=mae.mean().item(),
            mse_z_by_channel=mse.mean(dim=0).tolist(),
            mse_z_by_lead={"1-24": mse[:24].mean().item(),
                           "25-96": mse[24:].mean().item()},
        )
    if pm25 is not None:
        metrics.update(
            pm25_mae=mae[:, -1].mean().item() * scale,
            pm25_rmse=mse[:, -1].mean().sqrt().item() * scale,
            pm25_tail_count=tail_count,
            pm25_tail_mae=tail_absolute / tail_count if tail_count else None,
            pm25_tail_bias=tail_signed / tail_count if tail_count else None,
        )
    return metrics


@torch.inference_mode()
def latency(model, x):
    model.eval()
    x = x[:1].contiguous()
    for _ in range(WARMUP):
        model(x)
    times = []
    for _ in range(LATENCY_REPEATS):
        start = perf_counter()
        model(x)
        times.append((perf_counter() - start) * 1000)
    return {"mean": float(np.mean(times)), "median": float(np.median(times)),
            "p95": float(np.quantile(times, 0.95))}


def run(name, variant, splits, metadata, tail_loss):
    random.seed(SEED)
    np.random.seed(SEED)
    torch.manual_seed(SEED)
    model = MODELS[variant]().cpu()
    loss_fn = tail_loss if variant == "F" else nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)
    train = batches(splits["train"], training=True)
    val = batches(splits["val"])
    test = batches(splits["test"])
    best_mse = float("inf")
    best_epoch = 0
    history = []
    for epoch in range(1, MAX_EPOCHS + 1):
        lr = LEARNING_RATE * 0.5 ** (epoch - 1)
        optimizer.param_groups[0]["lr"] = lr
        model.train()
        started = perf_counter()
        for x, y in train:
            optimizer.zero_grad()
            loss = loss_fn(model(x), y.float())
            loss.backward()
            optimizer.step()
        train_seconds = perf_counter() - started
        val_mse = evaluate(model, val)["mse_z"]
        if not np.isfinite(val_mse):
            raise ValueError(f"{name}/{variant}: non-finite validation MSE at epoch {epoch}")
        history.append({"epoch": epoch, "learning_rate": lr, "train_seconds": train_seconds,
                        "val_mse_z": val_mse})
        print(f"{name:5s} {variant} epoch {epoch:2d}  train {train_seconds:6.2f}s"
              f"  val MSE {val_mse:.6f}", flush=True)
        if val_mse < best_mse:
            best_mse, best_epoch = val_mse, epoch
            best_state = deepcopy(model.state_dict())
        if epoch - best_epoch >= PATIENCE:
            break

    model.load_state_dict(best_state)
    pm25 = (metadata["scaler_scale"][-1], tail_loss.threshold_z) if tail_loss else None
    test_metrics = evaluate(model, test, test=True, pm25=pm25)
    timed_x, _ = next(iter(test))
    print(f"{name:5s} {variant} test MSE {test_metrics['mse_z']:.6f}"
          f"  MAE {test_metrics['mae_z']:.6f}", flush=True)
    return {
        "dataset": name,
        "variant": variant,
        "model": type(model).__name__,
        "training_loss": type(loss_fn).__name__,
        "trainable_parameters": sum(p.numel() for p in model.parameters() if p.requires_grad),
        "best_epoch": best_epoch,
        "best_val_mse_z": best_mse,
        "epochs": history,
        "mean_train_seconds_per_epoch": sum(row["train_seconds"] for row in history) / len(history),
        "inference_batch_1_ms": latency(model, timed_x),
        "test": test_metrics,
    }


def write_report(results):
    rows = results["runs"]
    threshold = results["datasets"]["Hanoi"]["pm25_p90_train"]
    lines = [
        "# §3.4 · Kết quả pilot A–F", "",
        f"Chạy trên CPU {results['environment']['cpu']} với 1 luồng PyTorch, "
        "seed 2021, cửa sổ 336 giờ, "
        "horizon 96 giờ và 7 kênh chuẩn hóa theo scaler fit trên train. "
        "Dùng batch 32, Adam, LR ở epoch thứ `e` bằng `0.005 × 0.5^(e−1)`, "
        "tối đa 10 epoch và patience 3. Chọn checkpoint bằng validation MSE thường. "
        "Bỏ batch lẻ khi train như loader gốc. Giữ batch cuối ở validation và test, "
        "cộng lỗi theo từng phần tử.", "",
        "A = DLinear gốc, B = Sparse-DLinear 24h, C = low-rank neo giá trị cuối, "
        "D = C + chu kỳ 24h có gate, E = EMA + low-rank, F = D + Tail-Weighted MSE. "
        "C–F dùng rank 8. Thời gian epoch chỉ gồm vòng huấn luyện. Latency là median "
        f"của {LATENCY_REPEATS} forward batch 1 sau {WARMUP} lần warm-up.", "",
        "## Test trên 7 kênh", "",
        "| Dữ liệu | Mô hình | Tham số | Epoch tốt nhất / đã chạy | MSE z | MAE z | s/epoch (TB) | ms/forward (median) |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for row in rows:
        test = row["test"]
        lines.append(
            f"| {row['dataset']} | {row['variant']} | {row['trainable_parameters']:,} | "
            f"{row['best_epoch']} / {len(row['epochs'])} | {test['mse_z']:.6f} | "
            f"{test['mae_z']:.6f} | {row['mean_train_seconds_per_epoch']:.3f} | "
            f"{row['inference_batch_1_ms']['median']:.4f} |"
        )
    lines += [
        "", "## Hà Nội · PM2.5", "",
        f"Ngưỡng P90 từ PM2.5 thô của tập train là **{threshold:g} μg/m³**. "
        "Tail MAE và Tail Bias tính trên các cặp cửa sổ–lead có nhãn thực đạt ngưỡng. "
        "Bias âm tương ứng với dự báo thấp hơn quan sát.", "",
        "| Mô hình | MAE (μg/m³) | RMSE (μg/m³) | Tail MAE (μg/m³) | Tail Bias (μg/m³) |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for row in rows:
        if row["dataset"] == "Hanoi":
            test = row["test"]
            lines.append(
                f"| {row['variant']} | {test['pm25_mae']:.3f} | {test['pm25_rmse']:.3f} | "
                f"{test['pm25_tail_mae']:.3f} | {test['pm25_tail_bias']:+.3f} |"
            )
    etth2 = {row["variant"]: row["test"]["mse_z"] for row in rows if row["dataset"] == "ETTh2"}
    hanoi = {row["variant"]: row["test"] for row in rows if row["dataset"] == "Hanoi"}
    d, f = hanoi["D"], hanoi["F"]
    lines += [
        "", "## So sánh chính", "",
        f"- ETTh2: B−A = {etth2['B'] - etth2['A']:+.6f} MSE z "
        f"({(etth2['B'] / etth2['A'] - 1) * 100:+.2f}%), "
        f"D−B = {etth2['D'] - etth2['B']:+.6f} và "
        f"D−A = {etth2['D'] - etth2['A']:+.6f}. Mốc +7,97% đến từ lượt Sparse trước đó. "
        "Các chênh lệch ở đây là số đo của seed 2021.",
        f"- Hà Nội, F−D: Tail MAE {f['pm25_tail_mae'] - d['pm25_tail_mae']:+.3f} μg/m³, "
        f"Tail Bias {f['pm25_tail_bias'] - d['pm25_tail_bias']:+.3f} μg/m³, "
        f"MAE PM2.5 {f['pm25_mae'] - d['pm25_mae']:+.3f} μg/m³ và "
        f"MSE z toàn bộ kênh {f['mse_z'] - d['mse_z']:+.6f}.",
    ]
    lines += ["", "[JSON chi tiết](section-3.4-pilot/evidence/pilot_results.json)", ""]
    (DOCS / "section-3.4-pilot/pilot-ablation-a-f.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    torch.set_num_threads(CPU_THREADS)
    torch.set_num_interop_threads(CPU_THREADS)
    results = {
        "config": {
            "seed": SEED, "seq_len": models.SEQ_LEN, "pred_len": models.PRED_LEN,
            "features": "M", "enc_in": models.CHANNELS, "label_len": 0,
            "batch_size": BATCH_SIZE, "num_workers": 0, "device": "cpu",
            "torch_intraop_threads": CPU_THREADS, "torch_interop_threads": CPU_THREADS,
            "optimizer": "Adam", "learning_rate": LEARNING_RATE, "max_epochs": MAX_EPOCHS,
            "patience": PATIENCE, "lradj": "type1", "train_drop_last": True,
            "validation_drop_last": False, "test_drop_last": False, "rank": 8,
            "period": 24, "ema_alpha": 0.2, "tail_weight": 3,
            "inference_batch_size": 1, "inference_warmup": WARMUP,
            "inference_repeats": LATENCY_REPEATS,
        },
        "environment": {
            "python": platform.python_version(), "python_executable": sys.executable,
            "torch": torch.__version__, "numpy": np.__version__, "pandas": pd.__version__,
            "platform": platform.platform(),
            "cpu": subprocess.check_output(
                ["sysctl", "-n", "machdep.cpu.brand_string"], text=True,
            ).strip() if platform.system() == "Darwin" else platform.processor(),
            "upstream_commit": subprocess.check_output(
                ["git", "-C", str(models.UPSTREAM), "rev-parse", "HEAD"], text=True,
            ).strip(),
        },
        "datasets": {},
        "runs": [],
    }
    for name in DATASETS:
        splits, metadata, tail_loss = load_dataset(name)
        results["datasets"][name] = metadata
        for variant in MODELS:
            if variant != "F" or tail_loss is not None:
                results["runs"].append(run(name, variant, splits, metadata, tail_loss))

    evidence = DOCS / "section-3.4-pilot/evidence/pilot_results.json"
    evidence.parent.mkdir(parents=True, exist_ok=True)
    evidence.write_text(json.dumps(results, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    write_report(results)


if __name__ == "__main__":
    main()
