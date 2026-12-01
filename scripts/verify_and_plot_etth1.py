#!/usr/bin/env python3
"""Verify ETTh1 dataset, checkpoint outputs, independent MSE/MAE, and plot error analysis."""

import argparse
import hashlib
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from torch.utils.data import DataLoader


EXPECTED_SHA256 = "f18de3ad269cef59bb07b5438d79bb3042d3be49bdeecf01c1cd6d29695ee066"
DEFAULT_RUN_NAME = (
    "ETTh1_336_96_DLinear_ETTh1_ftM_sl336_ll48_pl96_"
    "dm512_nh8_el2_dl1_df2048_fc1_ebtimeF_dtTrue_Exp_0"
)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_csv(csv_path):
    digest = sha256_file(csv_path)
    assert digest == EXPECTED_SHA256, f"SHA-256 mismatch: {digest} != {EXPECTED_SHA256}"

    df = pd.read_csv(csv_path)
    expected_cols = ["date", "HUFL", "HULL", "MUFL", "MULL", "LUFL", "LULL", "OT"]
    assert list(df.columns) == expected_cols, f"Unexpected columns: {list(df.columns)}"
    assert len(df) == 17420, f"Unexpected row count: {len(df)}"
    assert int(df.isnull().sum().sum()) == 0, "CSV contains missing values"

    dt = pd.to_datetime(df["date"])
    diffs = dt.diff().dropna()
    assert dt.is_monotonic_increasing, "Timestamps are not monotonically increasing"
    assert len(diffs.unique()) == 1 and diffs.iloc[0] == pd.Timedelta(hours=1), (
        f"Timestamps are not strictly 1-hour apart: {diffs.unique()}"
    )

    print("=== CSV Verification ===")
    print(f"Path      : {csv_path}")
    print(f"SHA-256   : {digest} (OK)")
    print(f"Rows/Cols : {df.shape[0]} rows, {df.shape[1] - 1} variates + date")
    print(f"Columns   : {list(df.columns)}")
    print(f"Time range: {dt.iloc[0]} -> {dt.iloc[-1]} (1h step, 0 nulls)")
    return df


def load_etth1_splits(ltsf_dir, data_path="ETTh1.csv"):
    sys.path.insert(0, ltsf_dir)
    from data_provider.data_loader import Dataset_ETT_hour  # noqa: E402

    root_path = os.path.join(ltsf_dir, "dataset") + os.sep
    size = [336, 48, 96]

    train_ds = Dataset_ETT_hour(
        root_path=root_path, flag="train", size=size,
        features="M", data_path=data_path, scale=True, timeenc=1, freq="h"
    )
    val_ds = Dataset_ETT_hour(
        root_path=root_path, flag="val", size=size,
        features="M", data_path=data_path, scale=True, timeenc=1, freq="h"
    )
    test_ds = Dataset_ETT_hour(
        root_path=root_path, flag="test", size=size,
        features="M", data_path=data_path, scale=True, timeenc=1, freq="h"
    )
    return train_ds, val_ds, test_ds


def collect_test_ground_truth(test_ds, batch_size=32, pred_len=96):
    test_loader = DataLoader(
        test_ds, batch_size=batch_size, shuffle=False, num_workers=0, drop_last=False
    )
    inputs = []
    trues = []
    for batch_x, batch_y, _, _ in test_loader:
        inputs.append(batch_x.numpy().astype(np.float32))
        trues.append(batch_y[:, -pred_len:, :].numpy().astype(np.float32))
    return np.concatenate(inputs, axis=0), np.concatenate(trues, axis=0)


def plot_window(
    out_path,
    title,
    hist_y,
    true_y,
    pred_y,
    var_name,
    win_idx,
    start_ts,
    end_ts,
    win_mse,
    win_mae,
    note_text,
):
    seq_len = len(hist_y)
    pred_len = len(true_y)
    x_hist = np.arange(-seq_len, 0)
    x_pred = np.arange(0, pred_len)

    fig, ax = plt.subplots(figsize=(11, 4.8), dpi=160)
    ax.plot(x_hist, hist_y, color="#4B5563", linewidth=1.3, label="Lịch sử đầu vào (336 giờ)")
    ax.plot(x_pred, true_y, color="#1D4ED8", linewidth=2.0, label="Giá trị thật (GroundTruth, 96 giờ)")
    ax.plot(x_pred, pred_y, color="#DC2626", linewidth=2.0, linestyle="--", label="Dự báo DLinear (Prediction, 96 giờ)")

    # Connect last history step to first target step visually for GroundTruth
    ax.plot([-1, 0], [hist_y[-1], true_y[0]], color="#1D4ED8", linewidth=1.2, alpha=0.6)
    ax.axvline(0, color="#111827", linestyle=":", linewidth=1.5, label="Ranh giới lịch sử / dự báo (t = 0)")
    ax.axvspan(0, pred_len - 1, color="#FEF3C7", alpha=0.28)

    ax.set_xlabel("Bước thời gian tương đối theo giờ (t < 0: 336h lịch sử, t = 0..95: 96h dự báo)")
    ax.set_ylabel(f"Giá trị {var_name} (thang chuẩn hóa z-score)")
    ax.set_xlim(-seq_len, pred_len - 1)
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, 1.01),
        ncol=2,
        fontsize=8.5,
        framealpha=0.95,
    )

    subtitle = (
        f"Biến: {var_name} | Cửa sổ test #{win_idx} | Mốc dự báo: {start_ts} -> {end_ts} | "
        f"MSE={win_mse:.4f}, MAE={win_mae:.4f}"
    )
    if note_text:
        subtitle = f"{subtitle}\n{note_text}"

    fig.suptitle(f"{title}\n{subtitle}", fontsize=10.2, y=0.99)
    fig.tight_layout(rect=[0, 0, 1, 0.87])
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Verify ETTh1 DLinear reproduction and generate plots.")
    parser.add_argument("--repo-root", default=os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    parser.add_argument("--run-name", default=DEFAULT_RUN_NAME)
    parser.add_argument("--plot-var", default="OT", help="Variable name to plot (default: OT)")
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Directory to write generated plots (default: docs/implementation/evidence/etth1)",
    )
    args = parser.parse_args()

    repo_root = os.path.abspath(args.repo_root)
    ltsf_dir = os.path.join(repo_root, "LTSF-Linear")
    csv_path = os.path.join(ltsf_dir, "dataset", "ETTh1.csv")
    ckpt_path = os.path.join(ltsf_dir, "checkpoints", args.run_name, "checkpoint.pth")
    pred_path = os.path.join(ltsf_dir, "results", args.run_name, "pred.npy")
    evidence_dir = (
        os.path.abspath(args.output_dir)
        if args.output_dir
        else os.path.join(repo_root, "docs", "implementation", "evidence", "etth1")
    )

    df = verify_csv(csv_path)
    var_names = list(df.columns[1:])
    if args.plot_var not in var_names:
        sys.stderr.write(
            "Error: Invalid --plot-var '{}'. Valid variables: {}\n".format(
                args.plot_var, ", ".join(var_names)
            )
        )
        sys.exit(1)

    os.makedirs(evidence_dir, exist_ok=True)
    assert os.path.isfile(ckpt_path), f"Missing checkpoint: {ckpt_path}"
    assert os.path.isfile(pred_path), f"Missing pred.npy: {pred_path}"

    train_ds, val_ds, test_ds = load_etth1_splits(ltsf_dir)
    print("\n=== Split & Scaler Verification ===")
    print(f"Window counts -> train: {len(train_ds)}, val: {len(val_ds)}, test: {len(test_ds)}")
    for split_name, ds, b1 in [("train", train_ds, 0), ("val", val_ds, 8304), ("test", test_ds, 11184)]:
        first_target_start = b1 + 336
        last_target_end = b1 + (len(ds) - 1) + 336 + 96
        print(
            f"  {split_name:5s}: slice=[{b1}:{b1 + len(ds.data_x)}], "
            f"target_range=[{first_target_start}:{last_target_end}] "
            f"(first_label={first_target_start}, last_label={last_target_end - 1})"
        )
    print(f"Scaler mean (train [0:8640]): {np.round(test_ds.scaler.mean_, 6).tolist()}")
    print(f"Scaler std  (train [0:8640]): {np.round(test_ds.scaler.scale_, 6).tolist()}")

    inputx, true = collect_test_ground_truth(test_ds)
    pred = np.load(pred_path)

    assert pred.shape == (2785, 96, 7), f"Unexpected pred.npy shape: {pred.shape}"
    assert true.shape == pred.shape, f"Shape mismatch: true {true.shape} vs pred {pred.shape}"
    assert np.isfinite(pred).all(), "pred.npy contains non-finite values"
    assert np.isfinite(true).all(), "true contains non-finite values"

    diff32 = pred.astype(np.float32) - true.astype(np.float32)
    mse32 = float(np.mean(diff32 ** 2))
    mae32 = float(np.mean(np.abs(diff32)))

    diff64 = pred.astype(np.float64) - true.astype(np.float64)
    mse64 = float(np.mean(diff64 ** 2))
    mae64 = float(np.mean(np.abs(diff64)))

    print("\n=== Independent Metric Verification (Standardized Scale) ===")
    print(f"pred dtype/shape : {pred.dtype}, {pred.shape}")
    print(f"true dtype/shape : {true.dtype}, {true.shape}")
    print(f"float32 -> MSE: {mse32:.16f}, MAE: {mae32:.16f}")
    print(f"float64 -> MSE: {mse64:.16f}, MAE: {mae64:.16f}")

    print("\n=== Per-Variable Error (float64) ===")
    for idx, name in enumerate(var_names):
        v_diff = diff64[:, :, idx]
        print(f"  {name:4s}: MSE={np.mean(v_diff ** 2):.6f}, MAE={np.mean(np.abs(v_diff)):.6f}")

    var_idx = var_names.index(args.plot_var)
    per_win_mae = np.mean(np.abs(diff64[:, :, var_idx]), axis=1)
    per_win_mse = np.mean(diff64[:, :, var_idx] ** 2, axis=1)

    best_idx = int(np.argmin(per_win_mae))
    worst_idx = int(np.argmax(per_win_mae))

    # In Dataset_ETT_hour: test border1 = 12*30*24 + 4*30*24 - 336 = 11184
    test_border1 = 12 * 30 * 24 + 4 * 30 * 24 - 336
    seq_len = 336
    pred_len = 96

    def window_timestamps(w_idx):
        pred_start_row = test_border1 + w_idx + seq_len
        pred_end_row = pred_start_row + pred_len - 1
        return str(df["date"].iloc[pred_start_row]), str(df["date"].iloc[pred_end_row]), pred_start_row

    best_start, best_end, best_row = window_timestamps(best_idx)
    worst_start, worst_end, worst_row = window_timestamps(worst_idx)

    print(f"\n=== Selected Windows for {args.plot_var} (by per-window MAE) ===")
    print(
        f"Best  window #{best_idx} (CSV start row {best_row}, {best_start} -> {best_end}): "
        f"MSE={per_win_mse[best_idx]:.6f}, MAE={per_win_mae[best_idx]:.6f}"
    )
    print(
        f"Worst window #{worst_idx} (CSV start row {worst_row}, {worst_start} -> {worst_end}): "
        f"MSE={per_win_mse[worst_idx]:.6f}, MAE={per_win_mae[worst_idx]:.6f}"
    )

    if args.plot_var == "OT":
        good_name = "etth1-forecast-good.png"
        poor_name = "etth1-forecast-poor.png"
    else:
        var_slug = args.plot_var.lower()
        good_name = f"etth1-forecast-{var_slug}-good.png"
        poor_name = f"etth1-forecast-{var_slug}-poor.png"

    good_path = os.path.join(evidence_dir, good_name)
    poor_path = os.path.join(evidence_dir, poor_name)
    n_win_str = f"{len(per_win_mae):,}".replace(",", ".")

    plot_window(
        out_path=good_path,
        title=f"Trường hợp dự báo bám tốt trên ETTh1 (min MAE trên biến {args.plot_var})",
        hist_y=inputx[best_idx, :, var_idx],
        true_y=true[best_idx, :, var_idx],
        pred_y=pred[best_idx, :, var_idx],
        var_name=args.plot_var,
        win_idx=best_idx,
        start_ts=best_start,
        end_ts=best_end,
        win_mse=per_win_mse[best_idx],
        win_mae=per_win_mae[best_idx],
        note_text=f"Tiêu chí chọn: argmin MAE từng cửa sổ trên {args.plot_var} trong {n_win_str} cửa sổ test",
    )

    plot_window(
        out_path=poor_path,
        title=f"Trường hợp dự báo sai rõ trên ETTh1 (max MAE trên biến {args.plot_var})",
        hist_y=inputx[worst_idx, :, var_idx],
        true_y=true[worst_idx, :, var_idx],
        pred_y=pred[worst_idx, :, var_idx],
        var_name=args.plot_var,
        win_idx=worst_idx,
        start_ts=worst_start,
        end_ts=worst_end,
        win_mse=per_win_mse[worst_idx],
        win_mae=per_win_mae[worst_idx],
        note_text=f"Tiêu chí chọn: argmax MAE từng cửa sổ trên {args.plot_var} trong {n_win_str} cửa sổ test",
    )

    # Also save a small JSON/text summary or print exact paths
    print(f"\nSaved plots:\n  {good_path}\n  {poor_path}")


if __name__ == "__main__":
    main()
