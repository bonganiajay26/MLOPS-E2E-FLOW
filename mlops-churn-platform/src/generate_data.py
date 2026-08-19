from pathlib import Path
import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "churn.csv"

with open(ROOT / "params.yaml", "r", encoding="utf-8") as f:
    params = yaml.safe_load(f)

rng = np.random.default_rng(params["data"]["random_state"])
n = params["data"]["rows"]

age = rng.integers(18, 75, n)
monthly = np.round(rng.uniform(20, 140, n), 2)
tenure = rng.integers(1, 73, n)
tickets = rng.poisson(2.2, n)
contract = rng.choice(
    ["month-to-month", "one-year", "two-year"],
    size=n,
    p=[0.58, 0.25, 0.17],
)

risk = (
    -1.8
    + 0.018 * (monthly - 65)
    - 0.035 * tenure
    + 0.28 * tickets
    + np.where(contract == "month-to-month", 1.0, 0)
    + np.where(contract == "two-year", -0.7, 0)
)
prob = 1 / (1 + np.exp(-risk))
churn = rng.binomial(1, prob)

df = pd.DataFrame({
    "age": age,
    "monthly_charges": monthly,
    "tenure_months": tenure,
    "support_tickets": tickets,
    "contract_type": contract,
    "churn": churn,
})

DATA.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(DATA, index=False)
print(f"Generated {len(df)} rows -> {DATA}")
