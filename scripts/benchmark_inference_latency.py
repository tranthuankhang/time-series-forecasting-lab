"""Measure CPU forward latency on the original §3.4 benchmark checkpoints."""
import hashlib
import json
import platform
from pathlib import Path
from statistics import median
from time import perf_counter_ns

import torch

from forecast_models import make_model
from train_forecasting import DATASETS, MODELS, ROOT, SEED, checkpoint_path, load_data

EVIDENCE = ROOT / "docs/implementation/evidence/inference-latency-34.json"
BATCHES = (1, 32)
WARMUP = 10
REPEATS = 50


def cpu_name():
    cpuinfo = Path("/proc/cpuinfo")
    if cpuinfo.exists():
        for line in cpuinfo.read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    return platform.processor()


@torch.inference_mode()
def measure(models, x, horizon):
    times = {name: [] for name in MODELS}
    for model in models.values():
        output = model(x)
        if output.shape != (len(x), horizon, x.shape[-1]) or not output.isfinite().all():
            raise ValueError("Invalid forecast")
    for i in range(WARMUP + REPEATS):
        for name in (MODELS if i % 2 == 0 else MODELS[::-1]):
            model = models[name]
            start = perf_counter_ns()
            output = model(x)
            elapsed = perf_counter_ns() - start
            del output
            if i >= WARMUP:
                times[name].append(elapsed)
    result = {m: dict(samples_ns=xs, median_ms=median(xs) / 1e6) for m, xs in times.items()}
    a, b = [result[m]["median_ms"] for m in MODELS]
    return dict(input_shape=list(x.shape), models=result, ratio=b / a)


def benchmark(name, spec, reference):
    splits, info = load_data(name)
    models = {}
    checkpoints = {}
    for m in MODELS:
        path = checkpoint_path(name, m)
        state = torch.load(path, map_location="cpu", weights_only=True)
        if (state["data"] != info or state["seed"] != SEED or state["model"] != m
                or reference["data"] != info or reference[m]["best_epoch"] != state["best_epoch"]):
            raise ValueError(f"Checkpoint differs from benchmark: {path}")
        model = make_model(m, spec, info["channels"])
        model.load_state_dict(state["weights"])
        models[m] = model.eval()
        checkpoints[m] = dict(path=path.relative_to(ROOT).as_posix(), best_epoch=state["best_epoch"],
                              sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                              parameters=sum(p.numel() for p in model.parameters()))
    batches = {}
    for size in BATCHES:
        x = splits["test"][:size, :spec.lookback].contiguous()
        if len(x) != size:
            raise ValueError("Insufficient test windows")
        batches[size] = measure(models, x, spec.horizon)
        print(name, size, batches[size]["ratio"], flush=True)
    return dict(checkpoints=checkpoints, csv_sha256=info["sha256"], batches=batches)


def main():
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    ref = json.loads(EVIDENCE.with_name("benchmark-34.json").read_text(encoding="utf-8"))
    if ref["seed"] != SEED:
        raise ValueError("Benchmark seed mismatch")
    evidence = dict(
        environment=dict(cpu=cpu_name(), platform=platform.platform(), python=platform.python_version(),
                         torch=str(torch.__version__), threads=torch.get_num_threads(),
                         interop_threads=torch.get_num_interop_threads(), mkldnn=torch.backends.mkldnn.enabled),
        protocol=dict(seed=SEED, batches=BATCHES, warmup=WARMUP, repeats=REPEATS, dtype="float32",
                      timer="perf_counter_ns", scope="eval, inference_mode, forward only",
                      input="first B contiguous test windows, identical input for both models",
                      order="alternate first model on each pair", ratio="median SparseConvBypass / median DLinear"),
        records={name: benchmark(name, spec, ref["records"][name]) for name, spec in DATASETS.items()})
    tmp = EVIDENCE.with_suffix(".tmp")
    tmp.write_text(json.dumps(evidence, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
                   encoding="utf-8")
    tmp.replace(EVIDENCE)


if __name__ == "__main__":
    main()
