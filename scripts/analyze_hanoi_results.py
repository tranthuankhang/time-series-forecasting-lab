import re
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
from numpy.lib.stride_tricks import sliding_window_view
from sklearn.preprocessing import StandardScaler

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = ROOT / "LTSF-Linear"
EVIDENCE = ROOT / "docs/implementation/evidence/new-dataset"
SEQ_LEN = 336
HORIZONS = (96, 192, 336, 720)


def split_sizes(row_count):
    num_train = int(row_count * 0.7)
    num_test = int(row_count * 0.2)
    return num_train, row_count - num_train - num_test, num_test


def reconstruct_test_windows(values, seq_len, pred_len):
    num_train, _, num_test = split_sizes(len(values))
    start = len(values) - num_test - seq_len
    if num_train == 0 or start < 0 or num_test < pred_len or min(seq_len, pred_len) < 1:
        raise ValueError("The dataset is too short for the requested test windows")

    scaler = StandardScaler().fit(values[:num_train])
    # Match the float32 input and target tensors used by Exp_Main.test.
    test_data = scaler.transform(values[start:]).astype(np.float32)
    windows = sliding_window_view(test_data, seq_len + pred_len, axis=0).swapaxes(1, 2)
    return windows[:, :seq_len], windows[:, seq_len:], scaler


def calculate_metrics(predictions, targets, pm25_scale):
    if predictions.shape != targets.shape:
        raise ValueError(f"Prediction shape {predictions.shape} != target shape {targets.shape}")

    errors = predictions - targets
    if not np.isfinite(errors).all():
        raise ValueError("Predictions and targets must be finite")
    pm25_errors = errors[..., -1]
    pm25_mse = np.mean(np.square(pm25_errors), dtype=np.float64)
    pm25_mae = np.mean(np.abs(pm25_errors), dtype=np.float64)
    # The train mean cancels when subtracting inverse-transformed values.
    metrics = (
        np.mean(np.square(errors), dtype=np.float64),
        np.mean(np.abs(errors), dtype=np.float64),
        pm25_mse,
        pm25_mae,
        pm25_mae * pm25_scale,
        np.sqrt(pm25_mse) * pm25_scale,
    )
    return metrics, pm25_errors


def select_extreme_windows(pm25_errors, pm25_scale):
    mae = np.mean(np.abs(pm25_errors), axis=1, dtype=np.float64)
    for label, index in (("Best", int(mae.argmin())), ("Worst", int(mae.argmax()))):
        rmse = np.sqrt(np.mean(np.square(pm25_errors[index]), dtype=np.float64))
        yield label, index, mae[index] * pm25_scale, rmse * pm25_scale


def plot_horizon_metrics(metrics):
    fig, ax = plt.subplots(figsize=(7.5, 4.5), layout="constrained")
    ax.plot(HORIZONS, metrics[:, 0], "o-", color="#24527a", label="MSE (z-score²)")
    ax.plot(HORIZONS, metrics[:, 1], "s-", color="#a74324", label="MAE (z-score)")
    ax.set(
        title="DLinear test error by horizon · Hanoi Air Quality",
        xlabel="Forecast horizon (hours)",
        ylabel="Error on standardized values",
        xticks=HORIZONS,
    )
    ax.grid(axis="y", alpha=0.25)
    ax.legend()
    fig.savefig(EVIDENCE / "hanoi-dlinear-horizon-metrics.png", dpi=180)
    plt.close(fig)


def plot_pm25_examples(dates, observed, predicted, pm25_errors, scaler):
    horizon = predicted.shape[1]
    test_start = len(dates) - split_sizes(len(dates))[2]
    scale, mean = scaler.scale_[-1], scaler.mean_[-1]
    fig, axes = plt.subplots(2, 1, figsize=(11, 7), layout="constrained")
    fig.suptitle("DLinear 96-hour PM2.5 forecasts · Hanoi Air Quality")
    for ax, (label, index, mae, rmse) in zip(axes, select_extreme_windows(pm25_errors, scale)):
        start = test_start + index
        end = start + horizon
        history = slice(start - SEQ_LEN, start)
        forecast = slice(start, end)
        first, last = dates.iloc[start], dates.iloc[end - 1]
        observed_max = observed[forecast].max()
        forecast_pm25 = predicted[index, :, -1].astype(np.float64) * scale + mean
        print(
            f"{label} 96 h: window={index}, {first} to {last}, "
            f"MAE={mae:.6f}, RMSE={rmse:.6f} μg/m³, "
            f"observed peak={observed_max:.6f}, predicted peak={forecast_pm25.max():.6f} μg/m³"
        )
        ax.plot(dates.iloc[history], observed[history], color="#6a737d", label="History (336 h)")
        ax.plot(dates.iloc[forecast], observed[forecast], color="#24527a", label="CAMS reference")
        ax.plot(dates.iloc[forecast], forecast_pm25, "--", color="#a74324", label="DLinear")
        ax.axvline(first, color="#6a737d", linestyle=":", linewidth=1)
        ax.set(
            title=f"{label} window {index} · {first:%Y-%m-%d %H:%M} to {last:%Y-%m-%d %H:%M}\n"
                  f"MAE {mae:.2f} · RMSE {rmse:.2f} μg/m³",
            ylabel="PM2.5 (μg/m³)",
        )
        ax.xaxis.set_major_locator(mdates.DayLocator(interval=3))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
        ax.grid(axis="y", alpha=0.25)
    axes[0].legend(loc="upper left", ncol=3)
    axes[-1].set_xlabel("Local time (Asia/Ho_Chi_Minh)")
    fig.savefig(EVIDENCE / "hanoi-dlinear-96-best-vs-worst-pm25.png", dpi=180)
    plt.close(fig)


def main():
    data = pd.read_csv(UPSTREAM / "dataset/hanoi_air_quality.csv", parse_dates=["date"])
    if data.shape[1] != 8 or data.columns[0] != "date" or data.columns[-1] != "pm2_5":
        raise ValueError("Expected date and seven pollutant columns with pm2_5 last")
    values = data.iloc[:, 1:].to_numpy()
    num_train, num_vali, num_test = split_sizes(len(values))
    print(f"Split: train={num_train}, validation={num_vali}, test={num_test}")
    print("Horizon | Windows | All MSE (z²) | All MAE (z) | PM2.5 MSE (z²) | "
          "PM2.5 MAE (z) | PM2.5 MAE (μg/m³) | PM2.5 RMSE (μg/m³)")

    rows = []
    for horizon in HORIZONS:
        log_path = EVIDENCE / f"dlinear-hanoi-{SEQ_LEN}-{horizon}.log"
        log = log_path.read_text(encoding="utf-8")
        result = re.search(
            r"^>+testing : ([\w.-]+)<+\s*^test (\d+)\s*^mse:([^,]+), mae:(\S+)",
            log,
            re.MULTILINE,
        )
        if result is None:
            raise ValueError(f"{log_path} has no final test result")
        run_id, logged_count, logged_mse, logged_mae = result.groups()
        predictions = np.load(UPSTREAM / "results" / run_id / "pred.npy", mmap_mode="r")
        _, targets, scaler = reconstruct_test_windows(values, SEQ_LEN, horizon)
        metrics, pm25_errors = calculate_metrics(predictions, targets, scaler.scale_[-1])
        if len(targets) != int(logged_count):
            raise ValueError(f"{log_path} test window count does not match reconstructed data")
        np.testing.assert_allclose(
            metrics[:2], [float(logged_mse), float(logged_mae)],
            atol=1e-5, rtol=0, err_msg=str(log_path),
        )
        rows.append(metrics)
        print(f"{horizon} | {len(targets)} | " + " | ".join(f"{value:.6f}" for value in metrics))
        if horizon == 96:
            examples = predictions, pm25_errors, scaler

    print("All four overall MSE/MAE pairs match their logs within 1e-5.")
    plot_horizon_metrics(np.array(rows))
    plot_pm25_examples(data["date"], values[:, -1], *examples)
    print(f"Figures saved in {EVIDENCE}")


if __name__ == "__main__":
    main()
