.PHONY: setup data validate train evaluate test api retrain docker

setup:
	pip install -r requirements.txt

data:
	python src/generate_data.py

validate:
	python src/validate_data.py

train:
	python src/train.py

evaluate:
	python src/evaluate.py

test:
	pytest -q

api:
	uvicorn api.main:app --reload --host 0.0.0.0 --port 8000

retrain:
	python src/retrain.py

docker:
	docker build -t mlops-churn:local .
