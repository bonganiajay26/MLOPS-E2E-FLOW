# MLOps Churn Platform — End-to-End Interview Project

A compact, interview-friendly MLOps project that demonstrates the full lifecycle:

**Data → Validation → Feature Engineering → Training → Evaluation → MLflow → Model Registry → FastAPI → Docker → CI/CD → Kubernetes/Helm → Monitoring → Retraining**

The goal is not to build the most complex ML system. The goal is to understand **why every MLOps component exists** and to be able to explain the flow naturally in an interview.

## Architecture

```text
                         GitHub
                           |
                     Push / Pull Request
                           |
                     GitHub Actions CI
                  /        |         \
              Unit Test   Lint    Security
                           |
                           v
                    Model Training
                           |
                 Data Validation
                           |
                Feature Engineering
                           |
                     Model Train
                           |
                      MLflow
                 /      |       \
          Parameters  Metrics   Artifacts
                           |
                    Model Registry
                           |
                      Approved
                           |
                    FastAPI Service
                           |
                     Docker Image
                           |
                 Container Registry
                           |
                    Helm / Kubernetes
                           |
                      /predict
                           |
              Prometheus / Grafana
                           |
           Infra + API + Model Monitoring
                           |
                    Drift / Trigger
                           |
                       Retrain
```

## What You Learn

- **Git**: source-code versioning
- **DVC**: data and pipeline versioning
- **MLflow**: experiment tracking and model registry
- **scikit-learn**: simple classification model
- **FastAPI**: model serving API
- **Docker**: reproducible packaging
- **GitHub Actions**: CI pipeline
- **Helm + Kubernetes**: deployment and scaling
- **Prometheus**: API metrics
- **Terraform**: infrastructure entry point
- **Retraining flow**: continuous-training concept

## Project Structure

```text
mlops-churn-platform/
├── api/
│   └── main.py
├── data/
│   └── .gitkeep
├── helm/
│   └── mlops-churn/
├── monitoring/
│   └── prometheus.yml
├── src/
│   ├── generate_data.py
│   ├── validate_data.py
│   ├── preprocess.py
│   ├── train.py
│   ├── evaluate.py
│   └── retrain.py
├── terraform/
│   └── main.tf
├── tests/
│   ├── test_api.py
│   └── test_validation.py
├── .github/workflows/
│   ├── ci.yml
│   └── docker.yml
├── Dockerfile
├── docker-compose.yml
├── dvc.yaml
├── params.yaml
├── requirements.txt
└── Makefile
```

# Quick Start

## 1. Create environment

```bash
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

## 2. Generate sample churn data

```bash
python src/generate_data.py
```

## 3. Validate data

```bash
python src/validate_data.py
```

## 4. Train model with MLflow tracking

```bash
python src/train.py
```

This creates:

- an MLflow experiment/run
- metrics such as accuracy, precision, recall and F1
- a saved model artifact
- `artifacts/model.joblib`

To inspect MLflow locally:

```bash
mlflow ui
```

Then open `http://127.0.0.1:5000`.

## 5. Evaluate

```bash
python src/evaluate.py
```

## 6. Start inference API

```bash
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

Test:

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "age": 35,
    "monthly_charges": 82.5,
    "tenure_months": 8,
    "support_tickets": 4,
    "contract_type": "month-to-month"
  }'
```

Docs:

```text
http://localhost:8000/docs
```

## 7. Docker

```bash
docker build -t mlops-churn:local .
docker run -p 8000:8000 mlops-churn:local
```

Or:

```bash
docker compose up --build
```

## 8. Kubernetes with Helm

```bash
helm upgrade --install churn-api ./helm/mlops-churn
kubectl get pods
kubectl get svc
```

## 9. DVC Pipeline

Initialize once:

```bash
dvc init
```

Run:

```bash
dvc repro
```

The DVC stages describe:

```text
generate → validate → train → evaluate
```

# Interview Explanation — 90 Seconds

> “I built the project around the complete ML lifecycle rather than only model training. The source code is maintained in Git, while the dataset and reproducible pipeline are managed with DVC. During training, MLflow records parameters, metrics and model artifacts so every model can be traced back to a specific run.
>
> The new model is evaluated against quality thresholds before promotion. Once approved, I package the inference application with FastAPI and Docker. CI runs tests and validation, builds the artifact and can publish the container image. The application is deployed to Kubernetes through Helm.
>
> In production I monitor infrastructure and API health using Prometheus-compatible metrics, while model-quality and drift checks are treated separately. When new data arrives or model performance degrades, the training pipeline can be rerun and a new model compared against the existing production model.
>
> The main difference from traditional DevOps is that MLOps manages not only code, but also data, experiments, models, model quality and retraining.”

# Interview Q&A

## Why DVC?

Git is ideal for source code, but large or changing datasets require a separate versioning mechanism. DVC lets the pipeline track which data version was used for a model run and makes the training process reproducible.

## Why MLflow?

MLflow provides experiment tracking so I can compare training runs and capture parameters, metrics and artifacts. A registry can then manage selected model versions separately from all experiments.

## Experiment Tracking vs Model Registry

- **Experiment tracking**: all training runs and results.
- **Model registry**: selected model versions intended for controlled lifecycle management.

## What does CI do?

```text
Commit
  ↓
Install dependencies
  ↓
Validate code
  ↓
Run tests
  ↓
Train/evaluate smoke test
  ↓
Build Docker image
```

## What does CD do?

```text
Approved artifact
  ↓
Container registry
  ↓
Helm values / GitOps update
  ↓
Kubernetes
  ↓
Health checks
  ↓
Progressive release / rollback
```

## What is Continuous Training?

```text
New Data
   ↓
Trigger / Drift / Schedule
   ↓
Validation
   ↓
Training
   ↓
Evaluation
   ↓
Compare with production model
   ↓
Approve
   ↓
Deploy
```

## What do you monitor?

### Infrastructure
- CPU
- memory
- pod restarts
- node health

### API
- request rate
- error rate
- latency

### Model
- prediction distribution
- model performance
- confidence
- data drift
- concept/model drift

## How do you know if an incident is data, model or infrastructure?

```text
API unavailable / pod errors / CPU saturation
    → Infrastructure or application issue

Input schema changed / nulls / distribution changed
    → Data issue

Infrastructure healthy + data valid + prediction quality drops
    → Model issue
```

## What would be different in a real enterprise system?

This demo intentionally keeps the ML model simple. In production I would add:

- object storage for datasets/artifacts
- a shared MLflow tracking server with database-backed metadata
- secrets management
- cloud IAM/workload identity
- image/security scanning
- managed container registry
- production-grade Kubernetes ingress
- autoscaling
- centralized logs/traces
- model approval workflows
- data-quality and drift monitoring
- auditability and governance
- rollback and canary strategies

# Architect-Level End-to-End Flow

```text
Business Problem
      ↓
Data Sources
      ↓
Data Validation
      ↓
Feature Engineering
      ↓
Training
      ↓
Experiment Tracking
      ↓
Evaluation
      ↓
Model Registry
      ↓
Approval Gate
      ↓
Containerization
      ↓
CI/CD
      ↓
Kubernetes / Model Serving
      ↓
Observability
      ↓
Model + Data Monitoring
      ↓
Retraining
      ↓
Governance / Audit / Cost
```

# Five Things to Memorize

1. **DevOps manages code; MLOps manages code + data + models.**
2. **Tracking records experiments; registry manages chosen model versions.**
3. **A model is not production-ready until it is served, monitored and recoverable.**
4. **Infrastructure monitoring and model monitoring are different.**
5. **Retraining must still pass validation; drift should not automatically push an unverified model to production.**
