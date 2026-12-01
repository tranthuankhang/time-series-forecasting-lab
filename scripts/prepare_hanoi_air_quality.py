import argparse
import hashlib
import re
from io import StringIO
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen

import pandas as pd


POLLUTANTS = [
    "pm10",
    "carbon_monoxide",
    "nitrogen_dioxide",
    "sulphur_dioxide",
    "ozone",
    "dust",
    "pm2_5",
]
DEFAULT_OUTPUT = (
    Path(__file__).resolve().parents[1] / "LTSF-Linear/dataset/hanoi_air_quality.csv"
)
API_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"


def transform_raw_csv(raw_text: str) -> tuple[pd.DataFrame, dict[str, int]]:
    header = re.search(r"^\ufeff?time,", raw_text, re.MULTILINE)
    if header is None:
        raise ValueError("Open-Meteo CSV is missing its time header")

    data = pd.read_csv(StringIO(raw_text[header.start():]))
    data.columns = data.columns.str.replace(r"\s+\([^()]*\)$", "", regex=True)
    data = data.rename(columns={"time": "date"})
    missing_columns = [name for name in POLLUTANTS if name not in data.columns]
    if missing_columns:
        raise ValueError(f"Open-Meteo CSV is missing columns: {', '.join(missing_columns)}")
    if data.empty:
        raise ValueError("Open-Meteo CSV has no observations")

    data = data[["date", *POLLUTANTS]]
    data["date"] = pd.to_datetime(data["date"], format="ISO8601")
    if data["date"].isna().any():
        raise ValueError("Open-Meteo CSV contains missing timestamps")
    data = data.sort_values("date", kind="stable")
    row_count = len(data)
    data = data.drop_duplicates("date", keep="first").reset_index(drop=True)

    values = data[POLLUTANTS].apply(pd.to_numeric, errors="coerce")
    null_count = int(values.isna().sum().sum())
    if null_count:
        values = values.interpolate().bfill().ffill()
    if values.isna().any().any():
        raise ValueError("Open-Meteo CSV contains a pollutant with no numeric observations")
    data[POLLUTANTS] = values

    data["date"] = data["date"].dt.strftime("%Y-%m-%d %H:%M:%S")
    if not data["date"].is_monotonic_increasing or not data["date"].is_unique:
        raise ValueError("Formatted timestamps must be strictly increasing")

    return data, {"duplicates": row_count - len(data), "nulls": null_count}


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare the Hanoi air quality CSV.")
    parser.add_argument("--input-csv", type=Path, help="Read a local Open-Meteo CSV.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--lat", type=float, default=21.0285)
    parser.add_argument("--lon", type=float, default=105.8542)
    parser.add_argument("--start-date", default="2022-12-01")
    parser.add_argument("--end-date", default="2026-11-30")
    args = parser.parse_args()

    try:
        if args.input_csv is not None:
            raw_text = args.input_csv.read_text(encoding="utf-8-sig")
        else:
            query = urlencode({
                "latitude": args.lat,
                "longitude": args.lon,
                "start_date": args.start_date,
                "end_date": args.end_date,
                "hourly": ",".join(["pm2_5", *POLLUTANTS[:-1]]),
                "timezone": "Asia/Ho_Chi_Minh",
                "format": "csv",
            })
            with urlopen(f"{API_URL}?{query}", timeout=60) as response:
                raw_text = response.read().decode("utf-8-sig")
        data, stats = transform_raw_csv(raw_text)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        data.to_csv(args.output, index=False)
        checksum = hashlib.sha256(args.output.read_bytes()).hexdigest()
    except HTTPError as error:
        detail = error.read(1024).decode("utf-8", errors="replace").strip()
        parser.exit(1, f"Open-Meteo request failed: {error}\n{detail}\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Could not prepare Hanoi air quality CSV: {error}\n")

    print(f"Rows: {len(data)}")
    print(f"Columns: {data.columns.tolist()}")
    print(f"Date range: {data['date'].iloc[0]} to {data['date'].iloc[-1]}")
    print(f"Duplicates removed: {stats['duplicates']}")
    print(f"Nulls filled: {stats['nulls']}")
    print(f"SHA-256: {checksum}")


if __name__ == "__main__":
    main()
