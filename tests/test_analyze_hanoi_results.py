import unittest

import numpy as np

from scripts.analyze_hanoi_results import (
    calculate_metrics,
    reconstruct_test_windows,
    select_extreme_windows,
    split_sizes,
)


class AnalyzeHanoiResultsTest(unittest.TestCase):
    def test_reconstructs_test_windows_with_train_only_scaler(self):
        values = np.column_stack((np.arange(21), np.arange(21) * 2)).astype(float)
        values[14:] += 100

        self.assertEqual(split_sizes(len(values)), (14, 3, 4))
        histories, targets, scaler = reconstruct_test_windows(values, seq_len=3, pred_len=2)

        np.testing.assert_allclose(scaler.mean_, [6.5, 13])
        np.testing.assert_allclose(scaler.scale_, values[:14].std(axis=0))
        self.assertEqual(histories.shape, (3, 3, 2))
        self.assertEqual(targets.shape, (3, 2, 2))
        for index in range(3):
            np.testing.assert_allclose(
                scaler.inverse_transform(histories[index]), values[14 + index:17 + index]
            )
            np.testing.assert_allclose(
                scaler.inverse_transform(targets[index]), values[17 + index:19 + index]
            )

    def test_metrics_use_all_channels_and_convert_pm25_errors(self):
        predictions = np.array([[[2, 1], [0, -3]], [[4, 2], [0, -2]]])
        targets = np.ones_like(predictions)
        metrics, pm25_errors = calculate_metrics(predictions, targets, pm25_scale=5)

        np.testing.assert_allclose(metrics, [4.75, 1.75, 6.5, 2, 10, 5 * np.sqrt(6.5)])
        np.testing.assert_array_equal(pm25_errors, [[0, -4], [1, -3]])
        with self.assertRaisesRegex(ValueError, "Prediction shape"):
            calculate_metrics(predictions, targets[:1], pm25_scale=5)

    def test_selects_best_and_worst_by_absolute_error(self):
        pm25_errors = np.array([[-9, 0], [0, 1], [-5, 5]])
        best, worst = select_extreme_windows(pm25_errors, pm25_scale=2)

        self.assertEqual(best[:3], ("Best", 1, 1))
        self.assertAlmostEqual(best[3], np.sqrt(2))
        self.assertEqual(worst, ("Worst", 2, 10, 10))
