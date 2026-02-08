import json
import pandas as pd
from pathlib import Path


def run_silver_transform(**context):
    """
    Transforms bronze JSON flight data into a cleaned silver CSV
    """

    ti = context["ti"]
    execution_date = context["ds_nodash"]

    # Pull bronze file path from XCom
    bronze_file = ti.xcom_pull(
        key="bronze_file",
        task_ids="bronze_ingest"
    )

    if not bronze_file:
        raise ValueError("Bronze file path not found in XCom")

    bronze_file = Path(bronze_file)

    if not bronze_file.exists():
        raise FileNotFoundError(f"Bronze file does not exist: {bronze_file}")

    # Create silver directory
    silver_dir = Path("/opt/airflow/data/silver")
    silver_dir.mkdir(parents=True, exist_ok=True)

    # Load bronze JSON
    with bronze_file.open("r") as f:
        raw = json.load(f)

    if "states" not in raw or raw["states"] is None:
        raise ValueError("Invalid bronze payload: 'states' missing")

    # ✅ FIX: define columns up front (safe for empty + real data)
    columns = [
        "icao24",           # 0
        "callsign",         # 1
        "origin_country",   # 2
        "time_position",    # 3
        "last_contact",     # 4
        "longitude",        # 5
        "latitude",         # 6
        "baro_altitude",    # 7
        "on_ground",        # 8
        "velocity",         # 9
        "true_track",       # 10
        "vertical_rate",    # 11
        "sensors",          # 12
        "geo_altitude",     # 13
        "squawk",           # 14
        "spi",              # 15
        "position_source"   # 16
    ]

    df_raw = pd.DataFrame(raw["states"], columns=columns)

    # Select silver columns
    df = df_raw[[
        "icao24",
        "origin_country",
        "velocity",
        "on_ground"
    ]]

    # Write silver output
    output_file = silver_dir / f"flights_silver_{execution_date}.csv"
    df.to_csv(output_file, index=False)

    # Push silver file path to XCom
    ti.xcom_push(
        key="silver_file",
        value=str(output_file)
    )

    print(f"Silver data written to {output_file}")
