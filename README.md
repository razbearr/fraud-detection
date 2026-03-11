# Fraud Detection API

A FastAPI microservice that scores incoming financial transactions for fraud probability using a trained Random Forest model.

## Stack
- **FastAPI** — REST API framework
- **scikit-learn** — Random Forest fraud classifier (~94% accuracy)
- **MySQL** — transaction + score persistence
- **JWT** — auth layer for all protected endpoints
- **Docker + docker-compose** — one-command setup

## Quickstart

```bash
# 1. Clone
git clone https://github.com/yourhandle/fraud-api
cd fraud-api

# 2. Set up env
cp .env.example .env
# Edit .env if you want custom secrets (optional for local dev)

# 3. Start everything (builds app, trains model, starts MySQL)
docker-compose up --build
```

API: http://localhost:8000  
Swagger docs: http://localhost:8000/docs

## Endpoints

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/auth/register` | ❌ | Create account |
| POST | `/auth/login` | ❌ | Get JWT token |
| POST | `/transactions/score` | ✅ | Score a transaction |
| GET | `/stats` | ✅ | Aggregate fraud analytics |

## Example Usage

```bash
# Register
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "you@example.com", "password": "yourpass"}'

# Login → copy the access_token
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "you@example.com", "password": "yourpass"}'

# Score a transaction
curl -X POST http://localhost:8000/transactions/score \
  -H "Authorization: Bearer <your_token>" \
  -H "Content-Type: application/json" \
  -d '{"amount": 9500.00, "merchant_category": "electronics", "frequency": 18}'

# View stats dashboard
curl http://localhost:8000/stats \
  -H "Authorization: Bearer <your_token>"
```

## ML Model

The Random Forest is trained in `ml/train.py`. It uses three features:
- `amount` — transaction value
- `merchant_category` — encoded category (grocery, electronics, travel, dining, entertainment, other)
- `frequency` — number of transactions by this user in the last 24h

If you have your own `dataset.csv`, place it in `ml/` with columns: `amount, merchant_category, frequency, is_fraud`. Otherwise a synthetic dataset is generated automatically at build time.

## Running Tests

```bash
pip install pytest
pytest tests/
```