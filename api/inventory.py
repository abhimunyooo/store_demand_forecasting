from predictor import forecast_lead_time_demand, stockout_probability, SAFETY_QUANTILES
import math

def inventory_recommendation(store: str, product: str, current_stock: float, service_level: float = 0.95):
    mu_lt = forecast_lead_time_demand(store, product)
    
    levels = sorted([float(k) for k in SAFETY_QUANTILES.keys()])
    closest_level = min(levels, key=lambda x: abs(x - service_level))
    z = float(SAFETY_QUANTILES[str(closest_level)])

    reorder_point = mu_lt + z
    
    reorder_qty = max(0, reorder_point - current_stock)
    reorder_qty = int(math.ceil(reorder_qty))
    
    risk = stockout_probability(mu_lt, current_stock)
    days_of_cover = current_stock / mu_lt if mu_lt > 0 else float("inf")
    
    return {
        "store": store,
        "product": product,
        "forecast_next_7_days": round(mu_lt, 2),
        "current_stock": current_stock,
        "service_level": service_level,
        "reorder_point": round(reorder_point, 2),
        "recommended_order_qty": reorder_qty,
        "stockout_probability": round(risk, 3),
        "days_of_cover": round(days_of_cover, 2)
    }
