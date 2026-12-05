"""Channel-independent forecasters used in the Lab 03 comparison."""

import math
import sys
from pathlib import Path
from types import SimpleNamespace

import torch.nn.functional as F
from torch import nn

UPSTREAM = Path(__file__).resolve().parents[1] / "LTSF-Linear"
sys.path.insert(0, str(UPSTREAM))
from models.DLinear import Model as DLinear, series_decomp


class SparseConvBypass(nn.Module):
    """DLinear trend plus a periodic seasonal projection and a recent-history bypass."""

    def __init__(self, lookback, horizon, period, bypass, *, use_conv=True, use_bypass=True):
        super().__init__()
        self.period = period
        self.horizon = horizon
        self.bypass = bypass
        self.left_pad = (-lookback) % period
        self.decompose = series_decomp(25)
        self.trend = nn.Linear(lookback, horizon)
        self.seasonal = nn.Linear(math.ceil(lookback / period), math.ceil(horizon / period))
        self.use_conv = use_conv
        self.use_bypass = use_bypass
        if use_conv:
            self.conv_in = nn.Conv1d(1, 4, 5, padding=2)
            self.conv_out = nn.Conv1d(4, 1, 5, padding=2)
            nn.init.zeros_(self.conv_out.weight)
            nn.init.zeros_(self.conv_out.bias)
        if use_bypass:
            self.bypass_in = nn.Linear(bypass, 16, bias=False)
            self.bypass_out = nn.Linear(16, horizon, bias=False)
            nn.init.zeros_(self.bypass_out.weight)

    def forward(self, x):
        seasonal, trend = self.decompose(x)
        batch, length, channels = x.shape
        history = seasonal.transpose(1, 2)
        series = history.reshape(batch * channels, 1, length)
        filtered = series
        if self.use_conv:
            filtered = series + self.conv_out(self.conv_in(series).relu())
        # Align the last observed period with the first forecast period.
        if self.left_pad:
            filtered = F.pad(filtered, (self.left_pad, 0), mode="replicate")
        cycles = filtered.reshape(batch, channels, -1, self.period)
        forecast = self.seasonal(cycles.transpose(-1, -2)).transpose(-1, -2)
        forecast = forecast.flatten(2)[:, :, :self.horizon]
        forecast = self.trend(trend.transpose(1, 2)) + forecast
        if self.use_bypass:
            recent = self.bypass_out(self.bypass_in(history[:, :, -self.bypass:]).relu())
            forecast = forecast + recent
        return forecast.transpose(1, 2)


def make_model(name, spec, channels):
    if name == "DLinear":
        return DLinear(SimpleNamespace(seq_len=spec.lookback, pred_len=spec.horizon,
                                       enc_in=channels, individual=False))
    if name in ("Sparse24h", "SparseConv1D", "SparseBypass", "SparseConvBypass"):
        return SparseConvBypass(
            spec.lookback, spec.horizon, spec.period, spec.bypass,
            use_conv=name in ("SparseConv1D", "SparseConvBypass"),
            use_bypass=name in ("SparseBypass", "SparseConvBypass"),
        )
    raise ValueError(f"Unknown model: {name}")
