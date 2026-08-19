from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "churn.csv"

REQUIRED_COLUMNS = {
    "age",
    "monthly_charges",
    "tenure_months",
    "support_tickets",
    "contract_type",
    "churn",
}
VALID_CONTRACTS = {"month-to-month", "one-year", "two-year"}

def validate_dataframe(df: pd.DataFrame) -> None:
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    if df[list(REQUIRED_COLUMNS)].isnull().any().any():
        raise ValueError("Null values detected in required columns")

    if not df["age"].between(18, 100).all():
        raise ValueError("Age outside expected range")

    if not (df["monthly_charges"] >= 0).all():
        raise ValueError("Negative monthly charges detected")

    if not (df["tenure_months"] >= 0).all():
        raise ValueError("Negative tenure detected")

    if not (df["support_tickets"] >= 0).all():
        raise ValueError("Negative support ticket count detected")

    invalid_contracts = set(df["contract_type"]) - VALID_CONTRACTS
    if invalid_contracts:
        raise ValueError(f"Unexpected contract types: {invalid_contracts}")

    if not set(df["churn"].unique()).issubset({0, 1}):
        raise ValueError("Target must contain only 0/1")

def main():
    df = pd.read_csv(DATA)
    validate_dataframe(df)
    print(f"Data validation passed: {len(df)} rows")

if __name__ == "__main__":
    main()
