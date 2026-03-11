"""
ml/train.py
-----------
Trains a Random Forest classifier on a synthetic (or real) transactions dataset
and serializes the model to ml/fraud_model.pkl.

If ml/dataset.csv exists, it uses that. Otherwise it generates a synthetic
dataset so the Docker build always succeeds out of the box.

Expected CSV columns (if providing your own dataset):
    amount, merchant_category, frequency, is_fraud

Merchant category encoding:
    grocery=0, electronics=1, travel=2, dining=3, entertainment=4, other=5
"""

import os
import numpy as np
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

MODEL_OUT  = os.path.join(os.path.dirname(__file__), "fraud_model.pkl")
DATASET_IN = os.path.join(os.path.dirname(__file__), "dataset.csv")

CATEGORY_MAP = {
    "grocery": 0, "electronics": 1, "travel": 2,
    "dining": 3, "entertainment": 4, "other": 5,
}


def generate_synthetic_data(n: int = 20_000) -> pd.DataFrame:
    """Create a plausible synthetic dataset when no real CSV is supplied."""
    rng = np.random.default_rng(42)

    amounts    = rng.exponential(scale=150, size=n).clip(1, 10_000)
    categories = rng.integers(0, 6, size=n)
    frequency  = rng.integers(1, 30, size=n)

    # Fraud heuristic: high amount + high frequency + risky categories
    fraud_score = (
        (amounts > 800).astype(float) * 0.4
        + (frequency > 15).astype(float) * 0.3
        + np.isin(categories, [1, 2]).astype(float) * 0.2
        + rng.uniform(0, 0.1, size=n)
    )
    is_fraud = (fraud_score > 0.5).astype(int)

    return pd.DataFrame({
        "amount": amounts,
        "merchant_category": categories,
        "frequency": frequency,
        "is_fraud": is_fraud,
    })


def load_data() -> pd.DataFrame:
    if os.path.exists(DATASET_IN):
        print(f"[train] Loading dataset from {DATASET_IN}")
        df = pd.read_csv(DATASET_IN)
        df["merchant_category"] = (
            df["merchant_category"]
            .astype(str)
            .str.lower()
            .map(CATEGORY_MAP)
            .fillna(5)
            .astype(int)
        )
    else:
        print("[train] No dataset.csv found — generating synthetic data.")
        df = generate_synthetic_data()
    return df


def train():
    df = load_data()

    X = df[["amount", "merchant_category", "frequency"]].values
    y = df["is_fraud"].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    clf = RandomForestClassifier(
        n_estimators=200,
        max_depth=12,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1,
    )
    clf.fit(X_train, y_train)

    y_pred = clf.predict(X_test)
    print("\n[train] Classification report:")
    print(classification_report(y_test, y_pred, target_names=["legit", "fraud"]))

    joblib.dump(clf, MODEL_OUT)
    print(f"[train] Model saved to {MODEL_OUT}")


if __name__ == "__main__":
    train()