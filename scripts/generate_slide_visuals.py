"""Generate clean, high-DPI visuals for Slide 11-17 in presentation/assets/."""

from pathlib import Path
import shutil

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "presentation/assets"
MODEL_BEHAVIOR = ROOT / "docs/implementation/evidence/model-behavior"

DARK = "#1e293b"
BLUE = "#1f618d"
BLUE_LIGHT = "#ebf5fb"
ORANGE = "#c05621"
ORANGE_LIGHT = "#fdf2e9"
GRAY = "#94a3b8"
GRAY_LIGHT = "#f1f5f9"
GREEN = "#1e8449"


def setup_style():
    plt.rcParams.update({
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "axes.edgecolor": "#cbd5e1",
        "axes.linewidth": 0.8,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
    })


def draw_folding_grid():
    """Slide 11: 14x24 folding grid illustrating 08:00 column across 14 days."""
    fig, ax = plt.subplots(figsize=(11.5, 4.4), dpi=200)
    ax.set_xlim(0, 11.5)
    ax.set_ylim(0, 4.4)
    ax.axis("off")

    # Left: 14x24 grid representation (show cols 0..3, 7(08:00), ..., 23; rows 1,2,3,...,14)
    cols_labels = ["00:00", "01:00", "...", "08:00", "...", "23:00"]
    rows_labels = ["Ngày 1", "Ngày 2", "Ngày 3", "...", "Ngày 14"]
    x0, y0 = 0.9, 3.25
    cw, ch = 0.78, 0.48

    ax.text(x0 + 3 * cw, 4.05, "Lịch sử 336 giờ xếp thành bảng (14 ngày × 24 giờ)",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color=DARK)

    for j, cl in enumerate(cols_labels):
        is_target = (cl == "08:00")
        ax.text(x0 + j * cw + cw / 2, y0 + 0.56, cl, ha="center", va="center",
                fontsize=9.5, fontweight="bold" if is_target else "normal",
                color=ORANGE if is_target else DARK)

    for i, rl in enumerate(rows_labels):
        y = y0 - i * ch
        ax.text(x0 - 0.12, y + ch / 2, rl, ha="right", va="center",
                fontsize=9.5, color=DARK if rl != "..." else GRAY)
        for j, cl in enumerate(cols_labels):
            x = x0 + j * cw
            is_target = (cl == "08:00")
            is_dots = (cl == "..." or rl == "...")
            if is_dots:
                fc = "white"
                ec = "#e2e8f0"
                txt = "···" if (cl == "..." and rl != "...") else ("⋮" if rl == "..." and cl != "..." else "")
            elif is_target:
                fc = ORANGE_LIGHT
                ec = ORANGE
                txt = "x(08h)"
            else:
                fc = GRAY_LIGHT
                ec = "#cbd5e1"
                txt = ""
            rect = patches.FancyBboxPatch(
                (x + 0.03, y + 0.03), cw - 0.06, ch - 0.06,
                boxstyle="round,pad=0.02,rounding_size=0.05",
                facecolor=fc, edgecolor=ec, linewidth=1.6 if is_target else 0.8,
            )
            ax.add_patch(rect)
            if txt:
                ax.text(x + cw / 2, y + ch / 2, txt, ha="center", va="center",
                        fontsize=8.5, fontweight="bold" if is_target else "normal",
                        color=ORANGE if is_target else GRAY)

    # Middle arrow & shared Linear(14 -> 4) box
    ax.annotate("", xy=(7.35, 2.3), xytext=(5.75, 2.3),
                arrowprops=dict(arrowstyle="->", lw=2.2, color=ORANGE))
    box = patches.FancyBboxPatch(
        (6.05, 2.55), 1.0, 0.72,
        boxstyle="round,pad=0.05,rounding_size=0.08",
        facecolor=BLUE_LIGHT, edgecolor=BLUE, linewidth=1.5,
    )
    ax.add_patch(box)
    ax.text(6.55, 2.91, "Linear\n14 → 4", ha="center", va="center",
            fontsize=10, fontweight="bold", color=BLUE)
    ax.text(6.55, 1.82, "Dùng chung\ncho cả 24 cột\n(chỉ 60 tham số)", ha="center", va="center",
            fontsize=9, color=DARK)

    # Right: 4 forecast days at 08:00
    fx0, fy0 = 7.55, 2.95
    ax.text(fx0 + 1.5, 4.05, "Dự báo 4 ngày tới (96 giờ)",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color=DARK)
    for k in range(4):
        y = fy0 - k * 0.56
        rect = patches.FancyBboxPatch(
            (fx0, y), 2.9, 0.44,
            boxstyle="round,pad=0.02,rounding_size=0.06",
            facecolor=ORANGE_LIGHT, edgecolor=ORANGE, linewidth=1.4,
        )
        ax.add_patch(rect)
        ax.text(fx0 + 1.45, y + 0.22, f"Ngày +{k + 1} · lúc 08:00",
                ha="center", va="center", fontsize=9.8, fontweight="bold", color=ORANGE)

    fig.tight_layout(pad=0.3)
    fig.savefig(ASSETS / "folding-24h-grid.png", dpi=200)
    plt.close(fig)


def draw_param_reduction():
    """Slide 12: Stacked horizontal bar comparing DLinear vs SparseConvBypass parameters."""
    fig, ax = plt.subplots(figsize=(10.5, 2.7), dpi=200)
    models = ["Bản cải tiến\n(SparseConvBypass)", "DLinear gốc"]
    y_pos = [0, 1]

    # DLinear: Trend 32352 + Seasonal 32352 = 64704
    ax.barh(1, 32352, height=0.46, color=BLUE, label="Nhánh Xu hướng (32.352)")
    ax.barh(1, 32352, left=32352, height=0.46, color="#7fb3d5", label="Phần dư đầy đủ (32.352)")
    ax.text(64704 + 900, 1, "64.704", va="center", fontsize=11, fontweight="bold", color=DARK)

    # Improved: Trend 32352 + Cycle 60 + Conv1D 45 + Bypass 2304 = 34761
    ax.barh(0, 32352, height=0.46, color=BLUE)
    ax.barh(0, 2304 + 60 + 45, left=32352, height=0.46, color=ORANGE,
            label="Phần dư cải tiến: Chu kỳ (60) + Conv1D (45) + Bypass (2.304)")
    ax.text(34761 + 900, 0, "34.761  (−46,3%)", va="center", fontsize=11, fontweight="bold", color=ORANGE)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(models, fontsize=11, fontweight="bold", color=DARK)
    ax.set_xlim(0, 77000)
    ax.set_xlabel("Số tham số học được (cấu hình theo giờ 336 → 96)", fontsize=10, color=DARK)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", linestyle=":", alpha=0.5)
    ax.legend(loc="upper center", bbox_to_anchor=(0.48, 1.24), ncol=3, frameon=False, fontsize=9)

    fig.tight_layout()
    fig.savefig(ASSETS / "param-reduction.png", dpi=200)
    plt.close(fig)


def draw_ablation_bars():
    """Slide 14: ETTh2 branch ablation horizontal bars."""
    fig, ax = plt.subplots(figsize=(9.5, 3.1), dpi=200)
    labels = ["Bỏ hiệu chỉnh Bypass", "Đủ hai nhánh\n(Mốc so)", "Bỏ hiệu chỉnh Conv1D"]
    values = [0.2771, 0.2871, 0.3727]
    colors = [GREEN, BLUE, ORANGE]
    notes = ["0,2771  (−3,5%)", "0,2871  (Mốc so)", "0,3727  (+29,8%)"]

    bars = ax.barh(labels, values, height=0.48, color=colors)
    ax.axvline(0.2871, color=DARK, linestyle="--", linewidth=1.2, alpha=0.65)
    for bar, val, note, col in zip(bars, values, notes, colors):
        if val < 0.2871:
            ax.text(val - 0.008, bar.get_y() + bar.get_height() / 2,
                    note, va="center", ha="right", fontsize=10.5, fontweight="bold", color="white")
        else:
            ax.text(val + 0.007, bar.get_y() + bar.get_height() / 2,
                    note, va="center", ha="left", fontsize=10.5, fontweight="bold", color=col)

    ax.set_xlim(0, 0.47)
    ax.set_xlabel("MSE chuẩn hóa trên toàn tập kiểm thử ETTh2 (giữ nguyên trọng số, thấp hơn tốt hơn)",
                  fontsize=9.8, color=DARK)
    ax.tick_params(axis="y", labelsize=10.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", linestyle=":", alpha=0.5)

    fig.tight_layout()
    fig.savefig(ASSETS / "etth2-ablation-branches.png", dpi=200)
    plt.close(fig)


def draw_hanoi_comparison():
    """Slide 17: Hanoi Air Quality DLinear vs SparseConvBypass across 4-30 days (drop_last=False)."""
    import numpy as np

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.2), dpi=200)
    horizons = ["4 ngày\n(96h)", "8 ngày\n(192h)", "14 ngày\n(336h)", "30 ngày\n(720h)"]
    x = np.arange(len(horizons))
    w = 0.36

    # Left panel: 7-channel normalized MSE
    mse_dl = [0.777812, 0.837724, 0.861611, 0.896453]
    mse_scb = [0.769666, 0.829765, 0.867803, 0.889467]
    b1 = ax1.bar(x - w / 2, mse_dl, width=w, color=BLUE, label="DLinear gốc")
    b2 = ax1.bar(x + w / 2, mse_scb, width=w, color=ORANGE, label="Bản cải tiến")
    for bar, val in zip(b1, mse_dl):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 0.012, f"{val:.3f}".replace(".", ","),
                 ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=BLUE)
    for bar, val in zip(b2, mse_scb):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 0.012, f"{val:.3f}".replace(".", ","),
                 ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=ORANGE)
    ax1.set_xticks(x, horizons)
    ax1.set_ylim(0, 1.03)
    ax1.set_ylabel("MSE chuẩn hóa 7 biến (thấp hơn tốt hơn)", fontsize=9.5, color=DARK)
    ax1.set_title("Hà Nội (4–30 ngày) · MSE tổng hợp 7 biến", fontsize=11, fontweight="bold", color=DARK, pad=10)
    ax1.legend(loc="upper left", frameon=False, fontsize=9)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.grid(axis="y", linestyle=":", alpha=0.5)

    # Right panel: Raw PM2.5 MAE (ug/m3)
    pm_dl = [18.4307, 19.5334, 19.9558, 20.4640]
    pm_scb = [18.4377, 19.5984, 20.3247, 20.5072]
    b3 = ax2.bar(x - w / 2, pm_dl, width=w, color=BLUE, label="DLinear gốc")
    b4 = ax2.bar(x + w / 2, pm_scb, width=w, color=ORANGE, label="Bản cải tiến")
    for bar, val in zip(b3, pm_dl):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 0.25, f"{val:.2f}".replace(".", ","),
                 ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=BLUE)
    for bar, val in zip(b4, pm_scb):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 0.25, f"{val:.2f}".replace(".", ","),
                 ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=ORANGE)
    ax2.set_xticks(x, horizons)
    ax2.set_ylim(0, 24.0)
    ax2.set_ylabel("MAE riêng PM2.5 (μg/m³ · thấp hơn tốt hơn)", fontsize=9.5, color=DARK)
    ax2.set_title("Hà Nội (4–30 ngày) · MAE riêng PM2.5", fontsize=11, fontweight="bold", color=DARK, pad=10)
    ax2.legend(loc="upper left", frameon=False, fontsize=9)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.grid(axis="y", linestyle=":", alpha=0.5)

    fig.text(0.5, 0.015,
             "Cùng thiết lập đánh giá · seed 2021 · drop_last=False · lookback 336h (bản cải tiến thắng MSE 7 biến ở 3/4 tầm)",
             ha="center", fontsize=9.2, color=DARK)
    fig.tight_layout(rect=[0, 0.05, 1, 1], w_pad=3.0)
    fig.savefig(ASSETS / "hanoi-pilot-comparison.png", dpi=200)
    plt.close(fig)


def draw_three_dataset_ablation():
    """Compare pilot ablations against each dataset's original DLinear MSE."""
    datasets = [
        ("Hà Nội · Biến động ngắn hạn mạnh", 0.777812, (0.780514, 0.776308, 0.774612, 0.769666)),
        ("ETTh1", 0.370864, (0.375363, 0.378968, 0.370875, 0.375983)),
        ("ETTh2", 0.298114, (0.300131, 0.294758, 0.297600, 0.287100)),
    ]
    variants = ["Gập 24h thuần\n32.412 tham số", "Thêm Conv1D\n32.457 tham số",
                "Thêm Bypass\n34.716 tham số", "Đủ Conv1D + Bypass\n34.761 tham số"]
    fig, axes = plt.subplots(1, 3, sharex=True, sharey=True, figsize=(13.5, 5.4), dpi=200)
    fig.subplots_adjust(left=0.17, right=0.98, top=0.78, bottom=0.24, wspace=0.16)
    fig.suptitle("Chênh lệch MSE so với DLinear gốc", y=0.98, fontsize=17,
                 fontweight="bold", color=DARK)
    fig.text(0.5, 0.90, "← Giảm lỗi (tốt hơn)    ·    Tăng lỗi →",
             ha="center", fontsize=11, color=DARK)

    for ax, (title, baseline, scores) in zip(axes, datasets):
        ax.set_title(f"{title}\nDLinear gốc · MSE {baseline:.6f}".replace(".", ","),
                     fontsize=11, color=DARK, pad=10)
        deltas = [100 * (mse - baseline) / baseline for mse in scores]
        ax.barh(range(len(variants)), deltas, height=0.34, color=[BLUE, ORANGE, "#7b5aa6", GREEN], zorder=2)
        ax.axvline(0, color=DARK, linewidth=1.2, zorder=3)
        for row, (delta, mse) in enumerate(zip(deltas, scores)):
            label = f"{delta:+.2f}%  ·  {mse:.6f}".replace("-", "−").replace(".", ",")
            ax.annotate(label, (delta, row), xytext=(0, 10), textcoords="offset points",
                        ha="left" if delta <= -1.2 else ("right" if delta >= 0.5 else "center"),
                        va="bottom", fontsize=9.8, fontweight="bold", color=DARK, zorder=4,
                        bbox=dict(facecolor="white", edgecolor="none", pad=1))

        ax.set_xlim(-4.8, 3.2)
        ax.set_ylim(3.47, -0.65)
        ax.set_xticks([-4, -2, 0, 2], ["−4%", "−2%", "0%", "+2%"])
        ax.set_yticks(range(len(variants)), variants)
        ax.tick_params(axis="both", labelsize=10, colors=DARK, length=0, pad=6)
        ax.grid(axis="x", linestyle=":", color=GRAY, alpha=0.55)
        for side in ("top", "left", "right"):
            ax.spines[side].set_visible(False)

    fig.text(0.17, 0.115, "Cùng thiết lập đánh giá · seed 2021 · 336 → 96 · drop_last=False",
             fontsize=9.5, color=DARK)
    fig.text(0.17, 0.065,
             "Benchmark chính ETTh2 (drop_last=False) · So với mô hình đủ hai nhánh, "
             "chênh lệch MSE khi tắt Conv1D là +29,8%, khi tắt Bypass là −3,5%.",
             fontsize=9.5, color=DARK)
    fig.savefig(ASSETS / "ablation-3-datasets.png", dpi=200)
    plt.close(fig)


def copy_and_crop_behavior_charts():
    """Copy 01-nine-datasets.png and crop ETTh2 panel + legend from 02-error-by-horizon.png."""
    shutil.copyfile(MODEL_BEHAVIOR / "01-nine-datasets.png", ASSETS / "nine-datasets-delta.png")

    src = Image.open(MODEL_BEHAVIOR / "02-error-by-horizon.png")
    w, h = src.size
    # Left panel is roughly x: 0 .. 0.49*w, plot height y: 0 .. 0.87*h; legend strip is y: 0.88*h .. h
    left_panel = src.crop((0, 0, int(w * 0.495), int(h * 0.87)))
    legend = src.crop((int(w * 0.30), int(h * 0.88), int(w * 0.70), h))
    lw, lh = left_panel.size
    gw, gh = legend.size
    canvas = Image.new("RGB", (lw, lh + gh), (255, 255, 255))
    canvas.paste(left_panel, (0, 0))
    canvas.paste(legend, ((lw - gw) // 2, lh))
    canvas.save(ASSETS / "etth2-error-by-horizon.png")


def main():
    setup_style()
    ASSETS.mkdir(parents=True, exist_ok=True)
    draw_folding_grid()
    draw_param_reduction()
    draw_ablation_bars()
    draw_hanoi_comparison()
    draw_three_dataset_ablation()
    copy_and_crop_behavior_charts()
    print("Generated slide visuals in", ASSETS)


if __name__ == "__main__":
    main()
