"""Compare both models on three hourly datasets with paired training seeds."""
import argparse
import json
import platform
from concurrent.futures import ProcessPoolExecutor
from statistics import mean, stdev

import numpy as np
import pandas as pd
import sklearn
import torch

from forecast_models import make_model
from run_unified_ablation_and_hanoi import HANOI
from train_forecasting import (BATCH, DATASETS, LR, MAX_EPOCHS, MODELS, PATIENCE,
                               ROOT, evaluate, load_dataset, train)

SEEDS = (2021, 2022, 2023)
SPECS = {"ETTh1": DATASETS["ETTh1"], "ETTh2": DATASETS["ETTh2"], "Hanoi": HANOI}
OUT = ROOT / "outputs/multi-seed-34"
EVIDENCE = ROOT / "docs/implementation/evidence/multi-seed-34.json"


def run_seed(seed):
    torch.set_num_threads(2)
    results = {}
    for name, spec in SPECS.items():
        splits, info, _ = load_dataset(name, spec)
        results[name] = dict(data=info, models={})
        for model_name in MODELS:
            path = OUT / f"seed-{seed}" / name / f"{model_name}.pt"
            print(f"seed={seed} {name} {model_name}", flush=True)
            train(name, model_name, splits, info, spec=spec, seed=seed, path=path)
            state = torch.load(path, map_location="cpu", weights_only=True)
            best = min(state["history"], key=lambda row: row["val"]["mse"])
            if (state["seed"] != seed or state["model"] != model_name or
                    state["data"] != info or state["best_epoch"] != best["epoch"]):
                raise ValueError(f"Inconsistent checkpoint: {path}")
            model = make_model(model_name, spec, info["channels"])
            model.load_state_dict(state["weights"])
            val = evaluate(model, splits["val"], spec)
            test = evaluate(model, splits["test"], spec)
            for metric in ("mse", "mae"):
                if abs(val[metric] - best["val"][metric]) > 1e-6:
                    raise ValueError(f"Validation mismatch: {path}")
            if test["elements"] != len(splits["test"]) * spec.horizon * info["channels"]:
                raise ValueError(f"Incomplete test: {path}")
            results[name]["models"][model_name] = dict(
                checkpoint=path.relative_to(ROOT).as_posix(), best_epoch=best["epoch"],
                history=state["history"], val=val, test=test,
                parameters=sum(p.numel() for p in model.parameters()))
    return results


def summarize(runs):
    summary = {}
    for name in SPECS:
        pairs = [run[name] for run in runs.values()]
        if any(pair["data"] != pairs[0]["data"] for pair in pairs):
            raise ValueError(f"{name}: dataset changed between seeds")
        summary[name] = {}
        for metric in ("mse", "mae"):
            values = {m: [r["models"][m]["test"][metric] for r in pairs] for m in MODELS}
            values["paired_delta"] = [b - a for a, b in zip(*(values[m] for m in MODELS))]
            summary[name][metric] = {m: dict(mean=mean(xs), sample_std=stdev(xs))
                                     for m, xs in values.items()}
            summary[name][metric]["improved_count"] = sum(x < 0 for x in values["paired_delta"])
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=3)
    args = parser.parse_args()
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        runs = dict(zip(SEEDS, pool.map(run_seed, SEEDS)))
    evidence = dict(
        protocol=dict(seeds=SEEDS, threads_per_worker=2, workers=args.workers, batch_size=BATCH,
                      optimizer="Adam", lr=LR, lr_decay_per_epoch=0.5, max_epochs=MAX_EPOCHS,
                      patience=PATIENCE, drop_last=False, selection="minimum validation MSE",
                      paired_delta="SparseConvBypass - DLinear", ddof=1),
        environment=dict(device="cpu", platform=platform.platform(), python=platform.python_version(),
                         torch=str(torch.__version__), numpy=np.__version__, pandas=pd.__version__,
                         sklearn=sklearn.__version__),
        runs=runs, summary=summarize(runs))
    tmp = EVIDENCE.with_suffix(".tmp")
    tmp.write_text(json.dumps(evidence, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
                   encoding="utf-8")
    tmp.replace(EVIDENCE)
    print(EVIDENCE)


if __name__ == "__main__":
    main()
