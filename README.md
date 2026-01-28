# Demand Forecasting & Inventory Recommendation System

An end-to-end machine learning system for retail demand forecasting and inventory optimization, built with:

- Time-series feature engineering
- Global XGBoost forecasting model
- Uncertainty modeling via empirical residuals
- Safety stock & reorder point logic
- FastAPI decision service
- Streamlit UI for interactive testing

This project mimics the core logic used in real supply-chain planning systems (e.g. SAP IBP, Blue Yonder, Oracle Demantra) at a smaller, educational scale.

---

## System Overview

Pipeline:

```

Historical Sales Data
↓
Daily SKU Aggregation
↓
Lag & Rolling Features
↓
XGBoost Lead-Time Demand Forecast
↓
Residual-Based Uncertainty Estimation
↓
Safety Stock & Reorder Point
↓
FastAPI Decision Engine
↓
Streamlit Recommendation UI

```

---

## Problem Statement

Given historical grocery store transactions, we want to:

1. Forecast demand for each (store, product) over the next lead time (7 days)
2. Quantify uncertainty and stockout risk
3. Compute safety stock for a desired service level
4. Recommend reorder quantities in real time

---

## Modeling Approach

### 1. Demand Forecasting
- Aggregation: Daily demand per (store, product)
- Features:
  - Lag: t-1, t-7, t-14
  - Rolling mean & std
  - Price & discount
  - Calendar features (day of week, month)
- Model: Global XGBoost Regressor
- Target: Lead-time demand (next 7 days)

### 2. Uncertainty Modeling
- Residual distribution from validation set
- Empirical quantiles for service levels:
  - 90%, 95%, 98%

### 3. Inventory Optimization

Reorder Point (ROP):

\[
ROP = \hat{D}_{LT} + SS_{\alpha}
\]

Where:
- \( \hat{D}_{LT} \) = Forecast lead-time demand
- \( SS_{\alpha} \) = Safety stock from residual quantile at service level \( \alpha \)

Stockout Probability:

\[
P(D_{LT} > Stock) = P(\epsilon > Stock - \hat{D}_{LT})
\]

Computed empirically from residuals.

---

## ⚙ FastAPI Endpoints

### 1. Forecast
```

GET /forecast?store=City%20Fresh%20Store&product=Apples

```

### 2. Stockout Risk
```

GET /risk?store=City%20Fresh%20Store&product=Apples&current_stock=5

```

### 3. Inventory Recommendation
```

POST /inventory/recommend
{
"store": "City Fresh Store",
"product": "Chicken Breast",
"current_stock": 2,
"service_level": 0.95
}

```

Response:
```json
{
  "forecast_next_7_days": 0.26,
  "reorder_point": 3.04,
  "recommended_order_qty": 2,
  "stockout_probability": 0.074,
  "days_of_cover": 7.84
}
```

---

## Streamlit UI

Minimal testing console to:

* Select store & product
* Enter current stock
* Choose service level
* Get real-time inventory recommendations

---

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start API

```bash
uvicorn api.main:app --reload
```

### 3. Start Streamlit

```bash
cd streamlit_app
streamlit run app.py
```

---

## Future Extensions

* EOQ optimization
* Hierarchical forecasting (store → aisle → SKU)
* Promotion lift & price elasticity modeling
* Monte Carlo simulation engine
* Multi-echelon inventory (warehouse → store)

---

## Key Learning Outcomes

* Time-series ML with global models
* Feature engineering for intermittent demand
* Probabilistic inventory control
* Production-style ML deployment (artifacts, API, UI)
* End-to-end system design thinking