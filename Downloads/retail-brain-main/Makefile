# ============================================
# Retail Brain OS — Unified Commands
# ============================================

.PHONY: setup dev dev-backend dev-frontend stop seed import-db test clean

# --- Setup ---
setup:
	pip install -r requirements.txt
	cd frontend && pnpm install

# --- Development ---
dev:
	docker-compose -f infra/docker-compose.yml up --build

dev-local: dev-backend dev-frontend

dev-backend:
	cd backend && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

dev-frontend:
	cd frontend && pnpm dev

stop:
	docker-compose -f infra/docker-compose.yml down

# --- Data & Models ---
seed:
	python scripts/generate_data.py

train-forecast:
	python scripts/train_forecast.py

predict:
	python scripts/predict_forecast.py

run-ci:
	python scripts/customer_intelligence.py

run-pricing:
	python scripts/pricing_optimization.py

import-db:
	cd backend && python -m app.utils.csv_importer

# --- New ML ---
train-all: train-rl train-anomaly
	@echo "All models trained"

train-rl:
	cd backend && python -m app.ml.rl_agent

train-anomaly:
	cd backend && python -m app.ml.anomaly_detector

# --- Testing ---
test:
	cd backend && python -m pytest tests/ -v

test-api:
	cd backend && python -m pytest tests/ -v -k "test_api"

# --- Build & Deploy ---
build:
	docker-compose -f infra/docker-compose.yml build

deploy:
	cd infra/cdk && cdk deploy

deploy-frontend:
	cd frontend && pnpm build
	aws s3 sync frontend/dist s3://$(S3_BUCKET) --delete

# --- Utilities ---
logs:
	docker-compose -f infra/docker-compose.yml logs -f

clean:
	docker-compose -f infra/docker-compose.yml down -v
	rm -rf frontend/node_modules frontend/dist
	rm -f backend/demo.db
