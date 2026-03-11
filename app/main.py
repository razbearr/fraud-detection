from fastapi import FastAPI
from app.database import Base, engine
from app.routes import auth, transactions, stats

# Create all tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Fraud Detection API",
    description="Score financial transactions for fraud probability using a Random Forest model.",
    version="1.0.0",
)

app.include_router(auth.router,         prefix="/auth",         tags=["Auth"])
app.include_router(transactions.router, prefix="/transactions", tags=["Transactions"])
app.include_router(stats.router,        prefix="/stats",        tags=["Stats"])


@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "message": "Fraud Detection API is running."}