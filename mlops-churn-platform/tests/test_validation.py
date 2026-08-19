import pandas as pd
import pytest
from src.validate_data import validate_dataframe

def valid_df():
    return pd.DataFrame([{
        "age": 30,
        "monthly_charges": 60.0,
        "tenure_months": 12,
        "support_tickets": 1,
        "contract_type": "one-year",
        "churn": 0,
    }])

def test_valid_data_passes():
    validate_dataframe(valid_df())

def test_missing_column_fails():
    df = valid_df().drop(columns=["age"])
    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_invalid_contract_fails():
    df = valid_df()
    df.loc[0, "contract_type"] = "invalid"
    with pytest.raises(ValueError):
        validate_dataframe(df)
