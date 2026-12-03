"""Forecasting models and loss for the §3.4 pilot."""

import math
import sys
from pathlib import Path
from types import SimpleNamespace

import torch
from torch import nn


UPSTREAM = Path(__file__).resolve().parents[1] / "LTSF-Linear"
sys.path.insert(0, str(UPSTREAM))

from models.DLinear import Model as DLinear, series_decomp


SEQ_LEN = 336
PRED_LEN = 96
CHANNELS = 7
PERIOD = 24


class DLinearBaseline(DLinear):
    def __init__(self):
        super().__init__(SimpleNamespace(
            seq_len=SEQ_LEN, pred_len=PRED_LEN, enc_in=CHANNELS, individual=False,
        ))


class SparseDLinear24h(nn.Module):
    def __init__(self):
        super().__init__()
        self.decompose = series_decomp(25)
        self.trend = nn.Linear(SEQ_LEN, PRED_LEN)
        self.seasonal = nn.Linear(SEQ_LEN // PERIOD, PRED_LEN // PERIOD)

    def forward(self, x):
        seasonal, trend = self.decompose(x)
        batch, _, channels = x.shape
        folded = seasonal.reshape(batch, SEQ_LEN // PERIOD, PERIOD, channels)
        seasonal = self.seasonal(folded.permute(0, 2, 3, 1))
        seasonal = seasonal.permute(0, 3, 1, 2).reshape(batch, PRED_LEN, channels)
        return seasonal + self.trend(trend.transpose(1, 2)).transpose(1, 2)


class SparseDLinearChannelMixer(SparseDLinear24h):
    """Sparse-DLinear 24h plus zero-initialized off-diagonal channel residual mixer (42 params)."""

    def __init__(self):
        super().__init__()
        self.channel_weight = nn.Parameter(torch.zeros(CHANNELS, CHANNELS))
        self.register_buffer("off_diag_mask", 1.0 - torch.eye(CHANNELS), persistent=False)

    def forward(self, x):
        base_out = super().forward(x)
        w = self.channel_weight * self.off_diag_mask
        return base_out + base_out @ w.t()


class SparseDLinearShortTermBypass(SparseDLinear24h):
    """Sparse-DLinear 24h plus zero-initialized 48h short-term seasonal residual bypass."""

    def __init__(self, bypass_len=48, hidden=16):
        super().__init__()
        self.bypass_len = bypass_len
        self.bypass_in = nn.Linear(bypass_len, hidden, bias=False)
        self.bypass_out = nn.Linear(hidden, PRED_LEN, bias=False)
        nn.init.zeros_(self.bypass_out.weight)

    def forward(self, x):
        seasonal, trend = self.decompose(x)
        batch, _, channels = x.shape
        folded = seasonal.reshape(batch, SEQ_LEN // PERIOD, PERIOD, channels)
        seasonal_fold = self.seasonal(folded.permute(0, 2, 3, 1))
        seasonal_fold = seasonal_fold.permute(0, 3, 1, 2).reshape(batch, PRED_LEN, channels)
        base_out = seasonal_fold + self.trend(trend.transpose(1, 2)).transpose(1, 2)
        short = seasonal[:, -self.bypass_len:].transpose(1, 2)
        bypass = self.bypass_out(self.bypass_in(short).relu()).transpose(1, 2)
        return base_out + bypass


class SparseDLinearConv1D(SparseDLinear24h):
    """Sparse-DLinear 24h with a lightweight channel-independent temporal Conv1D on seasonal."""

    def __init__(self, kernel_size=5, hidden_channels=4):
        super().__init__()
        pad = kernel_size // 2
        self.conv_in = nn.Conv1d(1, hidden_channels, kernel_size, padding=pad)
        self.conv_out = nn.Conv1d(hidden_channels, 1, kernel_size, padding=pad)
        nn.init.zeros_(self.conv_out.weight)
        nn.init.zeros_(self.conv_out.bias)

    def _conv_seasonal(self, seasonal):
        batch, seq_len, channels = seasonal.shape
        s = seasonal.transpose(1, 2).reshape(batch * channels, 1, seq_len)
        delta = self.conv_out(self.conv_in(s).relu())
        return seasonal + delta.reshape(batch, channels, seq_len).transpose(1, 2)

    def forward(self, x):
        seasonal, trend = self.decompose(x)
        seasonal = self._conv_seasonal(seasonal)
        batch, _, channels = x.shape
        folded = seasonal.reshape(batch, SEQ_LEN // PERIOD, PERIOD, channels)
        seasonal_fold = self.seasonal(folded.permute(0, 2, 3, 1))
        seasonal_fold = seasonal_fold.permute(0, 3, 1, 2).reshape(batch, PRED_LEN, channels)
        return seasonal_fold + self.trend(trend.transpose(1, 2)).transpose(1, 2)


class SparseDLinearConv1DBypass(SparseDLinearConv1D):
    """B + Temporal Conv1D + 48h Short-Term Bypass."""

    def __init__(self, kernel_size=5, hidden_channels=4, bypass_len=48, hidden=16):
        super().__init__(kernel_size=kernel_size, hidden_channels=hidden_channels)
        self.bypass_len = bypass_len
        self.bypass_in = nn.Linear(bypass_len, hidden, bias=False)
        self.bypass_out = nn.Linear(hidden, PRED_LEN, bias=False)
        nn.init.zeros_(self.bypass_out.weight)

    def forward(self, x):
        seasonal, trend = self.decompose(x)
        seasonal_conv = self._conv_seasonal(seasonal)
        batch, _, channels = x.shape
        folded = seasonal_conv.reshape(batch, SEQ_LEN // PERIOD, PERIOD, channels)
        seasonal_fold = self.seasonal(folded.permute(0, 2, 3, 1))
        seasonal_fold = seasonal_fold.permute(0, 3, 1, 2).reshape(batch, PRED_LEN, channels)
        base_out = seasonal_fold + self.trend(trend.transpose(1, 2)).transpose(1, 2)
        short = seasonal[:, -self.bypass_len:].transpose(1, 2)
        bypass = self.bypass_out(self.bypass_in(short).relu()).transpose(1, 2)
        return base_out + bypass


class AnchoredLowRankResidual(nn.Module):
    def __init__(self, rank=8):
        super().__init__()
        self.V = nn.Linear(SEQ_LEN, rank, bias=False)
        self.U = nn.Linear(rank, PRED_LEN, bias=False)

    def residual(self, z):
        return self.U(self.V(z.transpose(1, 2)).relu()).transpose(1, 2)

    def forward(self, x):
        anchor = x[:, -1:]
        return anchor + self.residual(x - anchor)


class AnchoredLowRankGatedCycle(AnchoredLowRankResidual):
    def __init__(self, rank=8):
        super().__init__(rank)
        self.gate = nn.Linear(2, 1)
        nn.init.zeros_(self.gate.weight)
        nn.init.constant_(self.gate.bias, math.log(0.05 / 0.95))

    def forward(self, x):
        blocks = x[:, -7 * PERIOD:].reshape(x.size(0), 7, PERIOD, x.size(2))
        blocks = blocks - blocks.mean(dim=2, keepdim=True)
        template = blocks.median(dim=1).values
        cycle = (template - template[:, -1:]).repeat(1, PRED_LEN // PERIOD, 1)
        day_change = (blocks[:, -1] - blocks[:, -2]).abs().mean(dim=1)
        recent_change = (x[:, -1] - x[:, -7]).abs()
        gate = self.gate(torch.stack((day_change, recent_change), dim=-1))
        return super().forward(x) + gate.sigmoid().transpose(1, 2) * cycle


class EMALowRank(AnchoredLowRankResidual):
    def __init__(self, rank=8):
        super().__init__(rank)
        decay = (0.8 ** torch.arange(SEQ_LEN, dtype=torch.float64)).float()
        self.register_buffer("decay", decay[:, None], persistent=False)

    def ema(self, x):
        # Subtract x_1 so the scan starts at zero, equivalent to s_1 = x_1.
        initial = x[:, :1]
        return initial + ((x - initial) / self.decay).cumsum(dim=1) * (0.2 * self.decay)

    def forward(self, x):
        smoothed = self.ema(x)
        return smoothed[:, -1:] + self.residual(x - smoothed)


class TailWeightedMSELoss(nn.Module):
    def __init__(self, threshold, pm25_mean, pm25_scale):
        super().__init__()
        self.threshold_z = (threshold - pm25_mean) / pm25_scale

    def forward(self, predictions, targets):
        squared = (predictions - targets).square()
        tail = targets[..., -1] >= self.threshold_z
        return (squared.sum() + 2 * (squared[..., -1] * tail).sum()) / (
            squared.numel() + 2 * tail.sum()
        )
