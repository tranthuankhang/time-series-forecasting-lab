"""Score the selected checkpoints on test and refresh the single benchmark report."""

import json
import os
import platform

import numpy as np
import pandas as pd
import torch

from forecast_models import make_model
from train_forecasting import DATASETS, MODELS, ROOT, SEED, checkpoint_path, evaluate, load_data

REPORT = ROOT / "docs/implementation/benchmark-34.md"
EVIDENCE = REPORT.parent / "evidence/benchmark-34.json"
BEGIN = "<!-- BEGIN MEASUREMENTS -->"
END = "<!-- END MEASUREMENTS -->"


def score(name, model_name, splits, info):
    path = checkpoint_path(name, model_name)
    state = torch.load(path, map_location="cpu", weights_only=True)
    if state["data"] != info or state["seed"] != SEED or state["model"] != model_name:
        raise ValueError(f"Checkpoint and benchmark configuration disagree: {path}")
    spec = DATASETS[name]
    model = make_model(model_name, spec, info["channels"])
    model.load_state_dict(state["weights"])
    best = min(state["history"], key=lambda row: row["val"]["mse"])
    if best["epoch"] != state["best_epoch"]:
        raise ValueError(f"Inconsistent validation history: {path}")
    test = evaluate(model, splits["test"], spec)
    expected = len(splits["test"]) * spec.horizon * info["channels"]
    if test["elements"] != expected or not np.isfinite([test["mse"], test["mae"]]).all():
        raise ValueError(f"Incomplete or invalid test metrics: {path}")
    print(f"{name} {model_name} test MSE {test['mse']:.6f}, MAE {test['mae']:.6f}", flush=True)
    return dict(parameters=sum(p.numel() for p in model.parameters()), best_epoch=best["epoch"],
                val=best["val"], test=test, history=state["history"])


def change(baseline, improved):
    return 100 * (improved / baseline - 1)


def render(records):
    rows = [
        "## So sánh trên test", "",
        "ΔMSE = 100 × (MSE cải tiến / MSE DLinear − 1). Giá trị âm là mức giảm lỗi so với baseline cùng hàng.", "",
        "| Bộ | DLinear MSE | Cải tiến MSE | ΔMSE | DLinear MAE | Cải tiến MAE |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    deltas = {}
    mae_wins = 0
    for name, record in records.items():
        a, b = [record[m]["test"] for m in MODELS]
        delta = change(a["mse"], b["mse"])
        deltas[name] = delta
        mae_wins += b["mae"] < a["mae"]
        rows.append(f"| {name} | {a['mse']:.6f} | {b['mse']:.6f} | {delta:+.2f}% | "
                    f"{a['mae']:.6f} | {b['mae']:.6f} |")
    wins = sum(d < 0 for d in deltas.values())
    low, high = min(deltas, key=deltas.get), max(deltas, key=deltas.get)
    rows.extend(["", f"Ở seed {SEED}, mô hình cải tiến có MSE test thấp hơn trên **{wins}/{len(records)} bộ** "
                 f"và MAE test thấp hơn trên **{mae_wins}/{len(records)} bộ**. "
                 f"ΔMSE trải từ **{deltas[low]:+.2f}% ({low})** đến **{deltas[high]:+.2f}% ({high})**. "
                 "Một seed chưa đo được độ dao động giữa các lần khởi tạo. ETTh1 và ETTh2 từng được xem "
                 "khi chọn kiến trúc ở giai đoạn pilot. Các số đo ở đây so hai mô hình chạy cùng giao thức trong repo.",
                 "", "## Checkpoint chọn bằng validation", "",
                 "| Bộ | Mô hình | Epoch tốt nhất / đã chạy | MSE val | MAE val | Tham số học |",
                 "|---|---|---:|---:|---:|---:|"])
    for name, record in records.items():
        for model_name in MODELS:
            r = record[model_name]
            rows.append(f"| {name} | {model_name} | {r['best_epoch']} / {len(r['history'])} | "
                        f"{r['val']['mse']:.6f} | {r['val']['mae']:.6f} | {r['parameters']:,} |")
    rows.extend(["", "## Dữ liệu và số mẫu", "",
                 "Ba số trong một ô lần lượt là train / validation / test. **Mốc** là một hàng CSV. "
                 "**Cửa sổ** là một mẫu dự báo đa biến. Khoảng số mẫu train mỗi epoch ở cột cuối "
                 "lấy từ lịch sử chạy của hai mô hình.", "",
                 "| Bộ / CSV | Tần suất | Kênh | Mốc CSV | Mốc chia tập | Cửa sổ hợp lệ | Train dùng/epoch |",
                 "|---|---|---:|---:|---|---|---:|"])
    for name, record in records.items():
        d = record["data"]
        observed = [e["samples"] for m in MODELS for e in record[m]["history"]]
        count = str(min(observed)) if min(observed) == max(observed) else f"{min(observed)}–{max(observed)}"
        nrows = " / ".join(map(str, d["rows"]))
        windows = " / ".join(str(d["windows"][s]) for s in ("train", "val", "test"))
        rows.append(f"| {name} · `{d['spec']['filename']}` | {d['spec']['frequency']} | {d['channels']} | "
                    f"{d['csv_rows']} | {nrows} | {windows} | {count} |")
    rows.extend(["", "Các khoảng dưới đây gồm cả hai đầu mút của từng đoạn dữ liệu. "
                 "Cột chu kỳ/bypass và L/H dùng đơn vị bước theo tần suất của hàng tương ứng.", "",
                 "| Bộ | L/H | Chu kỳ/bypass | Đoạn train | Đoạn validation | Đoạn test |",
                 "|---|---|---|---|---|---|"])
    for name, record in records.items():
        info = record["data"]
        s = info["spec"]
        dates = [" → ".join(info["intervals"][key]) for key in ("train", "val", "test")]
        rows.append(f"| {name} | {s['lookback']}/{s['horizon']} | {s['period']}/{s['bypass']} | "
                    + " | ".join(dates) + " |")
    rows.extend(["", "Số liệu đầy đủ cho từng lần train, SHA-256 của CSV, số phần tử test và phiên bản "
                 "môi trường đánh giá được lưu cùng bảng. [Dữ liệu kết quả](evidence/benchmark-34.json)"])
    return "\n".join(rows)


def main():
    missing = [str(checkpoint_path(name, m).relative_to(ROOT)) for name in DATASETS
               for m in MODELS if not checkpoint_path(name, m).is_file()]
    if missing:
        raise SystemExit("Train the missing checkpoints first:\n" + "\n".join(missing))
    torch.set_num_threads(2)
    records = {}
    for name in DATASETS:
        splits, info = load_data(name)
        records[name] = {"data": info}
        for model_name in MODELS:
            records[name][model_name] = score(name, model_name, splits, info)
    report = REPORT.read_text(encoding="utf-8")
    if report.count(BEGIN) != 1 or report.count(END) != 1:
        raise ValueError("Missing or duplicated report markers")
    head, body = report.split(BEGIN)
    _, tail = body.split(END)
    evidence = dict(seed=SEED, python=platform.python_version(), platform=platform.platform(),
                    torch=str(torch.__version__), numpy=np.__version__, pandas=pd.__version__,
                    records=records)
    metrics = json.dumps(evidence, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    EVIDENCE.parent.mkdir(parents=True, exist_ok=True)
    for path, content in ((EVIDENCE, metrics), (REPORT, head + BEGIN + "\n" + render(records) + "\n" + END + tail)):
        tmp = path.with_suffix(f".{os.getpid()}.tmp")
        tmp.write_text(content, encoding="utf-8")
        tmp.replace(path)


if __name__ == "__main__":
    main()
