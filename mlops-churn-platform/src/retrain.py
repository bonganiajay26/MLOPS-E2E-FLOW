"""
Simple continuous-training entry point.

In a real platform this would be triggered by one or more of:
- new labeled data
- a schedule
- detected drift
- an explicit business request

Important: retraining does NOT mean auto-promoting an unvalidated model.
The new candidate must still pass data validation, evaluation and approval.
"""
import subprocess
import sys

steps = [
    [sys.executable, "src/validate_data.py"],
    [sys.executable, "src/train.py"],
    [sys.executable, "src/evaluate.py"],
]

for step in steps:
    print("Running:", " ".join(step))
    subprocess.run(step, check=True)

print("Candidate retraining flow completed successfully.")
