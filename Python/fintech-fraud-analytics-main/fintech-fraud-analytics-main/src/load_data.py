import argparse
import shutil
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd

from database import DATABASE_PATH, RAW_DATA_DIR, ensure_project_directories, get_engine, initialize_database


KAGGLE_DATASET = "mlg-ulb/creditcardfraud"
RAW_CSV_PATH = RAW_DATA_DIR / "creditcard.csv"


def download_from_kaggle(output_dir: Path = RAW_DATA_DIR) -> Path | None:
    """Try to download the Kaggle dataset if the Kaggle CLI is configured."""
    if shutil.which("kaggle") is None:
        print("Kaggle CLI was not found. Skipping Kaggle download.")
        return None

    ensure_project_directories()
    command = [
        "kaggle",
        "datasets",
        "download",
        "-d",
        KAGGLE_DATASET,
        "-p",
        str(output_dir),
        "--unzip",
    ]
    subprocess.run(command, check=True)
    return RAW_CSV_PATH if RAW_CSV_PATH.exists() else None


def create_demo_dataset(rows: int = 10000, random_seed: int = 42) -> pd.DataFrame:
    """Create a small synthetic dataset with the same shape as Kaggle's creditcard.csv."""
    rng = np.random.default_rng(random_seed)
    fraud_probability = 0.012
    is_fraud = rng.binomial(1, fraud_probability, rows)

    data = {
        "Time": rng.integers(0, 172800, rows),
        "Amount": np.where(
            is_fraud == 1,
            rng.gamma(shape=2.0, scale=90.0, size=rows),
            rng.gamma(shape=2.2, scale=35.0, size=rows),
        ).round(2),
        "Class": is_fraud,
    }

    # The real dataset anonymizes card behavior into V1-V28 PCA features.
    for feature_number in range(1, 29):
        normal_values = rng.normal(0, 1, rows)
        fraud_shift = rng.normal(0.75 if feature_number in [1, 2, 3, 4, 14] else 0.15, 0.7, rows)
        data[f"V{feature_number}"] = np.where(is_fraud == 1, normal_values + fraud_shift, normal_values)

    return pd.DataFrame(data)


def load_source_data(source: str = "auto", csv_path: Path | None = None) -> pd.DataFrame:
    """Load Kaggle data, a user-provided CSV, or a generated demo dataset."""
    ensure_project_directories()

    if csv_path and csv_path.exists():
        print(f"Loading CSV from {csv_path}")
        return pd.read_csv(csv_path)

    if source in {"auto", "csv"} and RAW_CSV_PATH.exists():
        print(f"Loading CSV from {RAW_CSV_PATH}")
        return pd.read_csv(RAW_CSV_PATH)

    if source == "kaggle":
        downloaded_path = download_from_kaggle()
        if downloaded_path:
            print(f"Loading downloaded CSV from {downloaded_path}")
            return pd.read_csv(downloaded_path)

    print("Using generated demo data. Add data/raw/creditcard.csv to analyze the Kaggle dataset.")
    return create_demo_dataset()


def add_analytics_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Clean column names and add beginner-friendly analytics fields."""
    clean_df = df.copy()
    clean_df.columns = [column.strip() for column in clean_df.columns]

    required_columns = {"Time", "Amount", "Class"}
    missing_columns = required_columns.difference(clean_df.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    clean_df = clean_df.rename(
        columns={
            "Time": "time_seconds",
            "Amount": "amount",
            "Class": "class",
        }
    )

    for feature_number in range(1, 29):
        original_name = f"V{feature_number}"
        clean_name = f"v{feature_number}"
        if original_name in clean_df.columns:
            clean_df = clean_df.rename(columns={original_name: clean_name})
        elif clean_name not in clean_df.columns:
            clean_df[clean_name] = np.nan

    clean_df["transaction_id"] = range(1, len(clean_df) + 1)
    clean_df["transaction_hour"] = ((clean_df["time_seconds"] // 3600) % 24).astype(int)
    clean_df["amount_band"] = pd.cut(
        clean_df["amount"],
        bins=[-0.01, 10, 50, 100, 250, 500, float("inf")],
        labels=["$0-$10", "$10-$50", "$50-$100", "$100-$250", "$250-$500", "$500+"],
    ).astype(str)

    ordered_columns = [
        "transaction_id",
        "time_seconds",
        "amount",
        "class",
        "transaction_hour",
        "amount_band",
    ] + [f"v{feature_number}" for feature_number in range(1, 29)]

    return clean_df[ordered_columns]


def load_transactions_to_sql(df: pd.DataFrame) -> None:
    """Create the database and load transactions into the transactions table."""
    database_path = initialize_database(DATABASE_PATH)
    engine = get_engine(database_path)
    df.to_sql("transactions", engine, if_exists="append", index=False)
    print(f"Loaded {len(df):,} transactions into {database_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Load credit card fraud data into SQLite.")
    parser.add_argument("--source", choices=["auto", "csv", "kaggle", "demo"], default="auto")
    parser.add_argument("--csv-path", type=Path, default=None, help="Optional path to creditcard.csv")
    args = parser.parse_args()

    raw_df = create_demo_dataset() if args.source == "demo" else load_source_data(args.source, args.csv_path)
    transactions = add_analytics_columns(raw_df)
    load_transactions_to_sql(transactions)


if __name__ == "__main__":
    main()
