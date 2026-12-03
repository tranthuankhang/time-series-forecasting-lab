"""Run follow-up §3.4 experiments: D(r=16, r=32), B + TailWeightedMSE, and D(r=32) + TailWeightedMSE."""

import json
import random
from copy import deepcopy
from pathlib import Path
from time import perf_counter

import numpy as np
import torch
from torch import nn

import pilot_models_34 as models
import run_pilot_34 as base


FOLLOWUP_SPECS = [
    ("Hanoi", "D_r16", lambda: models.AnchoredLowRankGatedCycle(rank=16), False),
    ("Hanoi", "D_r32", lambda: models.AnchoredLowRankGatedCycle(rank=32), False),
    ("Hanoi", "B_tail", lambda: models.SparseDLinear24h(), True),
    ("Hanoi", "D_r32_tail", lambda: models.AnchoredLowRankGatedCycle(rank=32), True),
    ("ETTh1", "D_r16", lambda: models.AnchoredLowRankGatedCycle(rank=16), False),
    ("ETTh1", "D_r32", lambda: models.AnchoredLowRankGatedCycle(rank=32), False),
    ("ETTh2", "D_r16", lambda: models.AnchoredLowRankGatedCycle(rank=16), False),
    ("ETTh2", "D_r32", lambda: models.AnchoredLowRankGatedCycle(rank=32), False),
]


def run_one(name, label, builder, use_tail, splits, metadata, tail_loss):
    """Train and evaluate a single follow-up configuration under the base pilot protocol."""
    random.seed(base.SEED)
    np.random.seed(base.SEED)
    torch.manual_seed(base.SEED)
    model = builder().cpu()
    loss_fn = tail_loss if use_tail else nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=base.LEARNING_RATE)
    train_loader = base.batches(splits["train"], training=True)
    val_loader = base.batches(splits["val"])
    test_loader = base.batches(splits["test"])

    best_mse = float("inf")
    best_epoch = 0
    best_state = None
    history = []

    for epoch in range(1, base.MAX_EPOCHS + 1):
        lr = base.LEARNING_RATE * 0.5 ** (epoch - 1)
        optimizer.param_groups[0]["lr"] = lr
        model.train()
        started = perf_counter()
        for x, y in train_loader:
            optimizer.zero_grad()
            loss = loss_fn(model(x), y.float())
            loss.backward()
            optimizer.step()
        train_seconds = perf_counter() - started
        val_mse = base.evaluate(model, val_loader)["mse_z"]
        history.append({
            "epoch": epoch,
            "learning_rate": lr,
            "train_seconds": train_seconds,
            "val_mse_z": val_mse,
        })
        print(f"{name:5s} {label:10s} ep {epoch:2d}  train {train_seconds:5.2f}s  val MSE {val_mse:.6f}", flush=True)
        if val_mse < best_mse:
            best_mse, best_epoch = val_mse, epoch
            best_state = deepcopy(model.state_dict())
        if epoch - best_epoch >= base.PATIENCE:
            break

    model.load_state_dict(best_state)
    pm25 = (metadata["scaler_scale"][-1], tail_loss.threshold_z) if tail_loss else None
    test_metrics = base.evaluate(model, test_loader, test=True, pm25=pm25)
    timed_x, _ = next(iter(test_loader))
    print(f"{name:5s} {label:10s} TEST MSE {test_metrics['mse_z']:.6f}  MAE {test_metrics['mae_z']:.6f}", flush=True)
    return {
        "dataset": name,
        "variant": label,
        "model": type(model).__name__,
        "training_loss": type(loss_fn).__name__,
        "trainable_parameters": sum(p.numel() for p in model.parameters() if p.requires_grad),
        "best_epoch": best_epoch,
        "best_val_mse_z": best_mse,
        "epochs": history,
        "mean_train_seconds_per_epoch": sum(r["train_seconds"] for r in history) / len(history),
        "inference_batch_1_ms": base.latency(model, timed_x),
        "test": test_metrics,
    }


def write_followup_markdown(runs, threshold):
    """Write Markdown comparison table for follow-up runs."""
    lines = [
        "# §3.4 · Kết quả mở rộng: D(r=16, r=32) và B + Tail-Weighted MSE",
        "",
        "Chạy cùng giao thức CPU (`seed=2021`, `seq_len=336`, `pred_len=96`, `batch_size=32`, `lr=0.005`, `1 thread`) như `pilot-ablation-a-f.md`.",
        "",
        "## 1. Test trên 7 kênh (z-score)",
        "",
        "| Dữ liệu | Mô hình | Tham số | Epoch tốt nhất / đã chạy | MSE z | MAE z | s/epoch (TB) | ms/forward (median) |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for r in runs:
        t = r["test"]
        lines.append(
            f"| {r['dataset']} | {r['variant']} | {r['trainable_parameters']:,} | "
            f"{r['best_epoch']} / {len(r['epochs'])} | {t['mse_z']:.6f} | "
            f"{t['mae_z']:.6f} | {r['mean_train_seconds_per_epoch']:.3f} | "
            f"{r['inference_batch_1_ms']['median']:.4f} |"
        )

    lines += [
        "",
        "## 2. Hà Nội · PM2.5 (thang vật lý μg/m³)",
        "",
        f"Ngưỡng đuôi `P90_train = {threshold:g} μg/m³`.",
        "",
        "| Mô hình | MAE (μg/m³) | RMSE (μg/m³) | Tail MAE (μg/m³) | Tail Bias (μg/m³) |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for r in runs:
        if r["dataset"] == "Hanoi":
            t = r["test"]
            lines.append(
                f"| {r['variant']} | {t['pm25_mae']:.3f} | {t['pm25_rmse']:.3f} | "
                f"{t['pm25_tail_mae']:.3f} | {t['pm25_tail_bias']:.3f} |"
            )

    out_md = Path(base.DOCS) / "section-3.4-pilot/pilot-followup-rank-tail.md"
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    torch.set_num_threads(base.CPU_THREADS)
    datasets = {name: base.load_dataset(name) for name in ("Hanoi", "ETTh1", "ETTh2")}
    runs = []
    for ds_name, label, builder, use_tail in FOLLOWUP_SPECS:
        splits, metadata, tail_loss = datasets[ds_name]
        runs.append(run_one(ds_name, label, builder, use_tail, splits, metadata, tail_loss))

    out_json = Path(base.DOCS) / "section-3.4-pilot/evidence/followup_results.json"
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps({"runs": runs}, indent=2), encoding="utf-8")
    write_followup_markdown(runs, datasets["Hanoi"][1]["pm25_p90_train"])


if __name__ == "__main__":
    main()
