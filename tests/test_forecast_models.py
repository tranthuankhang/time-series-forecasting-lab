import unittest

import torch

from scripts.forecast_models import SparseConvBypass


class SeasonalOnly(torch.nn.Module):
    def forward(self, x):
        return x, torch.zeros_like(x)


class ForecastModelsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.addClassCleanup(torch.set_num_threads, torch.get_num_threads())
        torch.set_num_threads(1)

    def test_hourly_shape_and_parameters(self):
        model = SparseConvBypass(336, 96, 24, 48)
        self.assertEqual(sum(p.numel() for p in model.parameters()), 34761)
        self.assertEqual(model(torch.randn(2, 336, 7)).shape, (2, 96, 7))

    def test_partial_cycles_stay_aligned_to_forecast_origin(self):
        for lookback, horizon, period, bypass in ((104, 24, 24, 48), (336, 96, 144, 288),
                                                  (336, 96, 96, 192)):
            with self.subTest(period=period):
                model = SparseConvBypass(lookback, horizon, period, bypass)
                model.decompose = SeasonalOnly()
                with torch.no_grad():
                    model.trend.weight.zero_()
                    model.trend.bias.zero_()
                    model.seasonal.weight.zero_()
                    model.seasonal.weight[:, -1] = 1
                    model.seasonal.bias.zero_()
                    x = torch.arange(lookback * 3, dtype=torch.float32).reshape(1, lookback, 3)
                    torch.testing.assert_close(model(x), x[:, -period:][:, :horizon])


if __name__ == "__main__":
    unittest.main()
