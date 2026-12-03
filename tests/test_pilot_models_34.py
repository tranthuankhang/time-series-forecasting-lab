import unittest

import torch

from scripts.pilot_models_34 import (
    AnchoredLowRankGatedCycle,
    AnchoredLowRankResidual,
    DLinearBaseline,
    EMALowRank,
    SparseDLinear24h,
    SparseDLinearChannelMixer,
    SparseDLinearConv1D,
    SparseDLinearConv1DBypass,
    SparseDLinearShortTermBypass,
    TailWeightedMSELoss,
)


class PilotModelsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.addClassCleanup(torch.set_num_threads, torch.get_num_threads())
        torch.set_num_threads(1)

    def test_shape_and_trainable_parameters(self):
        x = torch.randn(2, 336, 7)
        for model_type, count in (
            (DLinearBaseline, 64704),
            (SparseDLinear24h, 32412),
            (AnchoredLowRankResidual, 3456),
            (AnchoredLowRankGatedCycle, 3459),
            (EMALowRank, 3456),
            (SparseDLinearChannelMixer, 32461),
            (SparseDLinearShortTermBypass, 34716),
            (SparseDLinearConv1D, 32457),
            (SparseDLinearConv1DBypass, 34761),
        ):
            with self.subTest(model=model_type.__name__):
                model = model_type()
                self.assertEqual(model(x).shape, (2, 96, 7))
                self.assertEqual(sum(p.numel() for p in model.parameters() if p.requires_grad),
                                 count)

    def test_zero_gate_recovers_anchored_residual_exactly(self):
        x = torch.randn(2, 336, 7)
        baseline = AnchoredLowRankResidual()
        gated = AnchoredLowRankGatedCycle()
        gated.V.load_state_dict(baseline.V.state_dict())
        gated.U.load_state_dict(baseline.U.state_dict())
        with torch.no_grad():
            gated.gate.bias.fill_(-torch.inf)
        torch.testing.assert_close(gated(x), baseline(x), rtol=0, atol=0)

    def test_cycle_is_relative_to_origin_and_repeats_at_initial_gate(self):
        day = torch.arange(24, dtype=torch.float32).view(1, 24, 1)
        x = day.repeat(1, 14, 7) + torch.arange(14).repeat_interleave(24).view(1, 336, 1)
        gated = AnchoredLowRankGatedCycle()
        with torch.no_grad():
            gated.U.weight.zero_()
        expected = x[:, -1:] + (0.05 * (day - day[:, -1:])).repeat(1, 4, 7)
        torch.testing.assert_close(gated(x), expected)

    def test_ema_matches_reference_recurrence(self):
        x = torch.randn(2, 336, 7)
        expected = [x[:, 0]]
        for step in x.unbind(dim=1)[1:]:
            expected.append(0.2 * step + 0.8 * expected[-1])
        torch.testing.assert_close(EMALowRank().ema(x), torch.stack(expected, dim=1))

    def test_tail_weight_applies_only_to_pm25_at_or_above_raw_threshold(self):
        targets = torch.tensor([[[8, 3], [8, 4], [8, 5]]], dtype=torch.float32)
        errors = torch.tensor([[[2, 1], [2, 3], [2, 4]]], dtype=torch.float32)
        predictions = targets + errors
        loss = TailWeightedMSELoss(threshold=10, pm25_mean=2, pm25_scale=2)
        self.assertAlmostEqual(loss(predictions, targets).item(), 8.8, places=6)
        self.assertEqual(loss(targets, targets).item(), 0.0)
