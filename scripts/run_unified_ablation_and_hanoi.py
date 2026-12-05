"""Run the §3.4 ablation and the four Hanoi forecast horizons on CPU."""

import json
import math
import os
import platform
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import pandas as pd
import torch

from forecast_models import UPSTREAM, make_model
from train_forecasting import (
    BATCH, DATASETS, LR, MAX_EPOCHS, PATIENCE, ROOT, SEED, DatasetSpec,
    checkpoint_path, evaluate, load_dataset, train,
)

REPORT = ROOT / "docs/implementation/unified-ablation-hanoi-34.md"
EVIDENCE = REPORT.parent / "evidence/unified-ablation-hanoi-34.json"
BENCHMARK = EVIDENCE.with_name("benchmark-34.json")
PARAMETERS = {
    "DLinear": 64704,
    "Sparse24h": 32412,
    "SparseConv1D": 32457,
    "SparseBypass": 34716,
    "SparseConvBypass": 34761,
}
HORIZON_MODELS = ("DLinear", "SparseConvBypass")
HORIZONS = (96, 192, 336, 720)
HANOI = DatasetSpec("hanoi_air_quality.csv", "1 giờ")
METRIC_TOLERANCE = 1e-6


def verify_benchmark(path, state, result, info, benchmark):
    reference = benchmark["records"][info["dataset"]]
    published = reference[state["model"]]
    if (benchmark["seed"] != state["seed"] or reference["data"] != info
            or published["parameters"] != result["parameters"]
            or published["best_epoch"] != state["best_epoch"]):
        raise ValueError(f"Checkpoint metadata differs from benchmark evidence: {path}")
    differences = {}
    for split in ("val", "test"):
        actual, expected = result[split], published[split]
        if actual["elements"] != expected["elements"]:
            raise ValueError(f"{path}: {split} element count differs from benchmark")
        differences[split] = {}
        for metric in ("mse", "mae"):
            delta = actual[metric] - expected[metric]
            if abs(delta) > METRIC_TOLERANCE:
                raise ValueError(f"{path}: {split} {metric} differs from benchmark by {delta:+.9g}")
            differences[split][metric] = delta
    return dict(reference=str(BENCHMARK.relative_to(ROOT)), absolute_tolerance=METRIC_TOLERANCE,
                measured_minus_published=differences)


def run_model(name, model_name, spec, splits, info, temp, benchmark, pm25_scale):
    path = checkpoint_path(name, model_name)
    reused = name in ("ETTh1", "ETTh2") and model_name in HORIZON_MODELS and path.is_file()
    if not reused:
        path = temp / name / str(spec.horizon) / f"{model_name}.pt"
        train(name, model_name, splits, info, spec=spec, path=path)

    state = torch.load(path, map_location="cpu", weights_only=True)
    if state["data"] != info or state["seed"] != SEED or state["model"] != model_name:
        raise ValueError(f"Checkpoint and experiment configuration disagree: {path}")
    best = min(state["history"], key=lambda row: row["val"]["mse"])
    if best["epoch"] != state["best_epoch"]:
        raise ValueError(f"Inconsistent validation history: {path}")

    model = make_model(model_name, spec, info["channels"])
    model.load_state_dict(state["weights"])
    parameters = sum(p.numel() for p in model.parameters())
    if spec.horizon == 96 and parameters != PARAMETERS[model_name]:
        raise ValueError(f"{model_name}: expected {PARAMETERS[model_name]} parameters, got {parameters}")
    val = evaluate(model, splits["val"], spec)
    test = evaluate(model, splits["test"], spec, pm25_scale=pm25_scale)
    for split, metrics in (("val", val), ("test", test)):
        expected = len(splits[split]) * spec.horizon * info["channels"]
        if metrics["elements"] != expected or not all(map(math.isfinite, metrics.values())):
            raise ValueError(f"{name}/{model_name}: incomplete or invalid {split} metrics")
    for metric in ("mse", "mae"):
        if abs(val[metric] - best["val"][metric]) > METRIC_TOLERANCE:
            raise ValueError(f"{path}: checkpoint validation {metric} disagrees with training history")

    result = dict(parameters=parameters, best_epoch=state["best_epoch"], val=val,
                  test=test, history=state["history"],
                  source="benchmark_checkpoint" if reused else "trained")
    if reused:
        result["checkpoint"] = str(path.relative_to(ROOT))
        result["benchmark_check"] = verify_benchmark(path, state, result, info, benchmark)
    print(f"{name} H={spec.horizon} {model_name} | test MSE {test['mse']:.6f}, "
          f"MAE {test['mae']:.6f}" + (" | khớp benchmark" if reused else ""), flush=True)
    return result


def run_dataset(name, spec, models, temp, benchmark):
    splits, info, scaler = load_dataset(name, spec)
    if info["channels"] != 7:
        raise ValueError(f"{name}: expected seven forecast variables")
    scale = float(scaler.scale_[-1]) if name == "Hanoi" else None
    results = {
        model: run_model(name, model, spec, splits, info, temp, benchmark, scale)
        for model in models
    }
    record = dict(data=info, models=results)
    if scale is not None:
        record["pm25_train_scale_ug_m3"] = scale
    return record


def render(ablation, horizons):
    rows = [
        "# §3.4 · Ablation và dự báo chất lượng không khí Hà Nội",
        "",
        f"Adam, seed {SEED}, batch {BATCH}, tối đa {MAX_EPOCHS} epoch, patience {PATIENCE}, "
        f"LR ban đầu {LR} và giảm một nửa mỗi epoch. Giữ batch cuối và dùng CPU 1 luồng "
        "PyTorch khi train mới và đánh giá. Chọn checkpoint theo MSE validation thấp nhất. "
        "Checkpoint benchmark được chấm lại và đối chiếu với bằng chứng gốc khi có sẵn.",
        "",
        "ETTh1/ETTh2 dùng cách chia 12/4/4 tháng của benchmark. Hà Nội chia theo thời gian "
        "70/10/20 (24.544 / 3.508 / 7.012 mốc). Scaler được fit trên train. MSE và MAE z-score "
        "tính trên toàn bộ cửa sổ test và cả 7 biến.",
        "",
        "## A · Ablation 336 → 96 giờ",
        "",
        "| Bộ dữ liệu | Mô hình | Tham số | MSE z | MAE z | Nguồn |",
        "|---|---|---:|---:|---:|---|",
    ]
    for name, record in ablation.items():
        for model, result in record["models"].items():
            test = result["test"]
            source = "Checkpoint benchmark đã đối chiếu" if "benchmark_check" in result else "Train mới"
            rows.append(f"| {name} | {model} | {result['parameters']} | {test['mse']:.6f} | "
                        f"{test['mae']:.6f} | {source} |")
    rows.extend([
        "", "## B · Hà Nội từ 4 đến 30 ngày", "",
        "Lookback 336 giờ, chu kỳ 24 giờ, bypass 48 giờ cho SparseConvBypass. "
        "Hai kết quả 96 giờ dùng lại lượt chạy phần A. MAE PM2.5 tính trên thang gốc (µg/m³).",
        "",
        "| Horizon (giờ / ngày) | Cửa sổ test | Mô hình | MSE z | MAE z | MAE PM2.5 (µg/m³) |",
        "|---|---:|---|---:|---:|---:|",
    ])
    for horizon, record in horizons.items():
        for model, result in record["models"].items():
            test = result["test"]
            rows.append(f"| {horizon} / {horizon // 24} | {record['data']['windows']['test']} | {model} | "
                        f"{test['mse']:.6f} | {test['mae']:.6f} | {test['pm25_mae_ug_m3']:.4f} |")
    rows.extend(["", "[JSON kết quả đầy đủ](evidence/unified-ablation-hanoi-34.json)"])
    return "\n".join(rows) + "\n"


def main():
    torch.set_num_threads(1)
    columns = pd.read_csv(UPSTREAM / "dataset" / HANOI.filename, nrows=0).columns
    if columns[-1] != "pm2_5":
        raise ValueError("Hanoi: expected pm2_5 as the last CSV column")
    benchmark = json.loads(BENCHMARK.read_text(encoding="utf-8"))
    specs = {name: DATASETS[name] for name in ("ETTh1", "ETTh2")}
    specs["Hanoi"] = HANOI
    with TemporaryDirectory(prefix="unified-forecasting-") as directory:
        temp = Path(directory)
        ablation = {
            name: run_dataset(name, spec, PARAMETERS, temp, benchmark)
            for name, spec in specs.items()
        }
        hanoi_96 = ablation["Hanoi"]
        horizons = {96: {**hanoi_96, "reused_from": "ablation.Hanoi",
                         "models": {model: hanoi_96["models"][model] for model in HORIZON_MODELS}}}
        for horizon in HORIZONS[1:]:
            horizons[horizon] = run_dataset("Hanoi", replace(HANOI, horizon=horizon),
                                            HORIZON_MODELS, temp, benchmark)
    evidence = dict(
        protocol=dict(seed=SEED, batch_size=BATCH, max_epochs=MAX_EPOCHS, patience=PATIENCE,
                      lr=LR, lr_decay_per_epoch=0.5, optimizer="Adam", drop_last=False,
                      device="cpu", torch_num_threads=torch.get_num_threads()),
        environment=dict(python=platform.python_version(), platform=platform.platform(),
                         torch=str(torch.__version__), numpy=np.__version__, pandas=pd.__version__),
        ablation=ablation, hanoi_horizons=horizons,
    )
    report = render(ablation, horizons)
    for path, content in ((EVIDENCE, json.dumps(evidence, indent=2, ensure_ascii=False,
                                               allow_nan=False) + "\n"), (REPORT, report)):
        tmp = path.with_suffix(f".{os.getpid()}.tmp")
        tmp.write_text(content, encoding="utf-8")
        tmp.replace(path)
    print("\n" + report, end="", flush=True)


if __name__ == "__main__":
    main()
