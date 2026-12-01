import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from scripts.prepare_hanoi_air_quality import transform_raw_csv


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/prepare_hanoi_air_quality.py"
RAW_CSV = """latitude,longitude,elevation,utc_offset_seconds,timezone,timezone_abbreviation
21.0,105.9,12,25200,Asia/Ho_Chi_Minh,GMT+7
cell_selection,nearest

time,pm2_5 (μg/m³),pm10 (μg/m³),carbon_monoxide (μg/m³),nitrogen_dioxide (μg/m³),sulphur_dioxide (μg/m³),ozone (μg/m³),dust (μg/m³)
2022-12-01T02:00,3,30,5,6,7,8,9
2022-12-01T00:00,1,10,5,6,7,8,9
2022-12-01T01:00,,20,5,6,7,8,9
2022-12-01T00:00,99,999,5,6,7,8,9
"""
EXPECTED_COLUMNS = [
    "date",
    "pm10",
    "carbon_monoxide",
    "nitrogen_dioxide",
    "sulphur_dioxide",
    "ozone",
    "dust",
    "pm2_5",
]
EXPECTED_DATES = [
    "2022-12-01 00:00:00",
    "2022-12-01 01:00:00",
    "2022-12-01 02:00:00",
]


class PrepareHanoiAirQualityTest(unittest.TestCase):
    def test_transform_raw_csv(self):
        data, stats = transform_raw_csv(RAW_CSV)

        self.assertEqual(data.columns.tolist(), EXPECTED_COLUMNS)
        self.assertEqual(data["date"].tolist(), EXPECTED_DATES)
        self.assertEqual(data["pm2_5"].tolist(), [1.0, 2.0, 3.0])
        self.assertFalse(data.isna().any().any())
        self.assertEqual(stats, {"duplicates": 1, "nulls": 1})

    def test_cli_with_local_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw_path = Path(tmp) / "raw.csv"
            output_path = Path(tmp) / "prepared" / "hanoi.csv"
            raw_path.write_text(RAW_CSV, encoding="utf-8")

            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--input-csv", str(raw_path),
                 "--output", str(output_path)],
                capture_output=True,
                text=True,
                check=True,
            )

            output = pd.read_csv(output_path)
            checksum = hashlib.sha256(output_path.read_bytes()).hexdigest()
            self.assertEqual(output.columns.tolist(), EXPECTED_COLUMNS)
            self.assertEqual(output["date"].tolist(), EXPECTED_DATES)
            self.assertEqual(output["pm2_5"].tolist(), [1.0, 2.0, 3.0])
            self.assertIn(f"SHA-256: {checksum}", result.stdout)
