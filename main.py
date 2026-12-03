import os
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine
from src.load_data import load_idempotently

PROJECT_ROOT = Path(__file__).resolve().parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"


def main():
    database_url = os.getenv("COMPUTEIQ_DATABASE_URL",
                             "postgresql+psycopg://computeiq:computeiq_dev@127.0.0.1:5433/computeiq")

    engine = create_engine(database_url)

    instances = pd.read_csv(RAW_DIR / "instances.csv")

    metrics = pd.read_csv(RAW_DIR / "instance_metrics.csv",
                          parse_dates=["timestamp"])

    try:
        load_idempotently(engine, instances, metrics)
        print("Data loaded successfully!")
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()