import joblib
import numpy as np
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), "../../ml/fraud_model.pkl")

# Merchant categories the model was trained on
CATEGORY_MAP = {
    "grocery": 0,
    "electronics": 1,
    "travel": 2,
    "dining": 3,
    "entertainment": 4,
    "other": 5,
}

_model = None

def load_model():
    global _model
    if _model is None:
        if not os.path.exists(MODEL_PATH):
            raise RuntimeError(
                "Model file not found at ml/fraud_model.pkl. "
                "Run `python ml/train.py` first."
            )
        _model = joblib.load(MODEL_PATH)
    return _model


def predict_fraud(amount: float, merchant_category: str, frequency: int) -> tuple[float, bool]:
    """
    Returns (fraud_score, is_fraud).
    fraud_score: probability 0.0 – 1.0
    is_fraud:    True if score >= 0.5
    """
    model = load_model()
    cat_encoded = CATEGORY_MAP.get(merchant_category.lower(), 5)
    features = np.array([[amount, cat_encoded, frequency]])
    fraud_score = float(model.predict_proba(features)[0][1])
    return fraud_score, fraud_score >= 0.5