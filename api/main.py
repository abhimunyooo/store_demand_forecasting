from fastapi import FastAPI
from schemas import InventoryRequest, InventoryResponse
from inventory import inventory_recommendation
from predictor import forecast_lead_time_demand
from predictor import stockout_probability

app = FastAPI(title="Demand Forecasting & Inventory Optimization API")

@app.post("/inventory/recommend", response_model=InventoryResponse)
def recommend_inventory(req: InventoryRequest):
    result = inventory_recommendation(
        store=req.store,
        product=req.product,
        current_stock=req.current_stock,
        service_level=req.service_level
    )
    return result

@app.get("/forecast")
def forecast(store: str, product: str):
    mu_lt = forecast_lead_time_demand(store, product)
    return {
        "store": store,
        "product": product,
        "horizon_days": 7,
        "forecast_next_7_days": round(mu_lt, 2)
    }

@app.get("/risk")
def stockout_risk(store: str, product: str, current_stock: float):
    mu_lt = forecast_lead_time_demand(store, product)
    risk = stockout_probability(mu_lt, current_stock)
    return {
        "store": store,
        "product": product,
        "current_stock": current_stock,
        "stockout_probability": round(risk, 3)
    }
