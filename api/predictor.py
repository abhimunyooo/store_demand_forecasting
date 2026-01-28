import json
import joblib
import numpy as np
import pandas as pd
from pathlib import Path
from config import ARTIFACT_DIR

# Load model
model = joblib.load(ARTIFACT_DIR / "xgb_leadtime_model.pkl")

# Load feature schema
with open(ARTIFACT_DIR / "feature_schema.json") as f:
    feature_schema = json.load(f)

FEATURE_COLS = feature_schema["features"]
LEAD_TIME = feature_schema["lead_time_days"]

# Load safety stock quantiles
with open(ARTIFACT_DIR / "safety_stock_quantiles.json") as f:
    SAFETY_QUANTILES = json.load(f)

# Load residuals for stockout probability
RESIDUALS = np.load(ARTIFACT_DIR / "residuals.npy")

# Load latest feature store
LATEST_FEATURES = pd.read_parquet(ARTIFACT_DIR / "latest_features.parquet")


def get_latest_features(store: str, product: str):
    row = LATEST_FEATURES[
        (LATEST_FEATURES["store_name"] == store) &
        (LATEST_FEATURES["product_name"] == product)
    ]
    if row.empty:
        raise ValueError("SKU not found in feature store")
    return row.iloc[0][FEATURE_COLS].values.reshape(1, -1)


def forecast_lead_time_demand(store: str, product: str):
    X = get_latest_features(store, product)
    mu_lt = model.predict(X)[0]
    return float(mu_lt)


def stockout_probability(mu_lt: float, current_stock: float):
    threshold = current_stock - mu_lt
    return float((RESIDUALS > threshold).mean())
