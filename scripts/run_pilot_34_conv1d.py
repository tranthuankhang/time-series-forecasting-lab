"""Run B + Conv1D and B + Conv1D + Bypass on Hanoi, ETTh1, ETTh2."""

import json
from pathlib import Path
import torch

import pilot_models_34 as models
import run_pilot_34 as base
import run_pilot_34_followup as fu


SPECS = [
    ("Hanoi", "B_conv1d", lambda: models.SparseDLinearConv1D(), False),
    ("Hanoi", "Y_conv1d_bypass", lambda: models.SparseDLinearConv1DBypass(), False),
    ("Hanoi", "B_conv1d_tail", lambda: models.SparseDLinearConv1D(), True),
    ("Hanoi", "Y_conv1d_bypass_tail", lambda: models.SparseDLinearConv1DBypass(), True),
    ("ETTh1", "B_conv1d", lambda: models.SparseDLinearConv1D(), False),
    ("ETTh1", "Y_conv1d_bypass", lambda: models.SparseDLinearConv1DBypass(), False),
    ("ETTh2", "B_conv1d", lambda: models.SparseDLinearConv1D(), False),
    ("ETTh2", "Y_conv1d_bypass", lambda: models.SparseDLinearConv1DBypass(), False),
]


def main():
    torch.set_num_threads(base.CPU_THREADS)
    datasets = {name: base.load_dataset(name) for name in ("Hanoi", "ETTh1", "ETTh2")}
    runs = []
    for ds_name, label, builder, use_tail in SPECS:
        splits, metadata, tail_loss = datasets[ds_name]
        runs.append(fu.run_one(ds_name, label, builder, use_tail, splits, metadata, tail_loss))

    out_json = Path(base.DOCS) / "section-3.4-pilot/evidence/conv1d_results.json"
    out_json.write_text(json.dumps({"runs": runs}, indent=2), encoding="utf-8")

    threshold = datasets["Hanoi"][1]["pm25_p90_train"]
    lines = [
        "# §3.4 · Kết quả thử nghiệm B + Conv1D & B + Conv1D + Bypass",
        "",
        "Conv1D là bộ lọc thời gian channel-independent (`1 -> 4 -> 1`, `kernel_size=5`, khởi tạo residual `0`, `+45` params) đặt trên nhánh Seasonal trước bước gập 24h.",
        "",
        "| Dữ liệu | Mô hình | Tham số | Epoch | MSE z | MAE z | s/epoch | ms/forward |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for r in runs:
        t = r["test"]
        lines.append(
            f"| {r['dataset']} | {r['variant']} | {r['trainable_parameters']:,} | "
            f"{r['best_epoch']}/{len(r['epochs'])} | {t['mse_z']:.6f} | {t['mae_z']:.6f} | "
            f"{r['mean_train_seconds_per_epoch']:.3f} | {r['inference_batch_1_ms']['median']:.4f} |"
        )
    lines += [
        "",
        f"## Hà Nội · PM2.5 (`P90_train = {threshold:g} μg/m³`)",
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
    (Path(base.DOCS) / "section-3.4-pilot/pilot-conv1d-results.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
