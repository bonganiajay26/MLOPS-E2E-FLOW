from pathlib import Path
import json
import joblib
import mlflow
import mlflow.sklearn
import pandas as pd
import yaml

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from preprocess import FEATURES, TARGET, build_preprocessor
from validate_data import validate_dataframe

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "churn.csv"
ARTIFACTS = ROOT / "artifacts"
MODEL_PATH = ARTIFACTS / "model.joblib"
METRICS_PATH = ARTIFACTS / "metrics.json"

with open(ROOT / "params.yaml", "r", encoding="utf-8") as f:
    params = yaml.safe_load(f)

def main():
    ARTIFACTS.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA)
    validate_dataframe(df)

    X = df[FEATURES]
    y = df[TARGET]

    train_cfg = params["training"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=train_cfg["test_size"],
        random_state=train_cfg["random_state"],
        stratify=y,
    )

    pipeline = Pipeline([
        ("preprocess", build_preprocessor()),
        ("model", RandomForestClassifier(
            n_estimators=train_cfg["n_estimators"],
            max_depth=train_cfg["max_depth"],
            random_state=train_cfg["random_state"],
            class_weight="balanced",
        )),
    ])

    mlflow.set_experiment("customer-churn")
    with mlflow.start_run():
        mlflow.log_params({
            "algorithm": "RandomForestClassifier",
            "n_estimators": train_cfg["n_estimators"],
            "max_depth": train_cfg["max_depth"],
            "test_size": train_cfg["test_size"],
        })

        pipeline.fit(X_train, y_train)
        pred = pipeline.predict(X_test)

        metrics = {
            "accuracy": accuracy_score(y_test, pred),
            "precision": precision_score(y_test, pred, zero_division=0),
            "recall": recall_score(y_test, pred, zero_division=0),
            "f1": f1_score(y_test, pred, zero_division=0),
        }
        mlflow.log_metrics(metrics)
        mlflow.sklearn.log_model(pipeline, name="model")

        joblib.dump(pipeline, MODEL_PATH)
        METRICS_PATH.write_text(json.dumps(metrics, indent=2), encoding="utf-8")

        print(json.dumps(metrics, indent=2))
        print(f"Saved model -> {MODEL_PATH}")

if __name__ == "__main__":
    main()
