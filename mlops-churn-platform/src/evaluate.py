from pathlib import Path
import json
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
METRICS = ROOT / "artifacts" / "metrics.json"

with open(ROOT / "params.yaml", "r", encoding="utf-8") as f:
    params = yaml.safe_load(f)

def main():
    metrics = json.loads(METRICS.read_text(encoding="utf-8"))
    gate = params["quality_gate"]

    print("Model metrics:")
    for k, v in metrics.items():
        print(f"  {k}: {v:.4f}")

    failures = []
    if metrics["accuracy"] < gate["min_accuracy"]:
        failures.append(
            f"accuracy {metrics['accuracy']:.4f} < {gate['min_accuracy']}"
        )
    if metrics["f1"] < gate["min_f1"]:
        failures.append(
            f"f1 {metrics['f1']:.4f} < {gate['min_f1']}"
        )

    if failures:
        print("QUALITY GATE FAILED")
        for item in failures:
            print(f"- {item}")
        sys.exit(1)

    print("QUALITY GATE PASSED")

if __name__ == "__main__":
    main()
