.PHONY: install test train run docker-build docker-run clean

install:
	pip install -r requirements.txt

test:
	pytest tests/ -v

train-regression:
	python src/models/train_regression.py --arch resnet50 --epochs 30

train-classification:
	python src/models/train_classification.py --arch efficientnetb0 --epochs 30

extract-features:
	python src/models/extract_features.py --model-type regression
	python src/models/extract_features.py --model-type classification

train-ensemble:
	python src/models/train_tabular.py --task regression
	python src/models/train_tabular.py --task classification

run-backend:
	uvicorn src.app.main:app --host 0.0.0.0 --port 8000 --reload

run-frontend:
	cd src/frontend && npm run dev

docker-build:
	docker-compose build

docker-run:
	docker-compose up

clean:
	rm -rf __pycache__
	rm -rf src/__pycache__
	rm -rf src/*/__pycache__
	rm -rf .pytest_cache