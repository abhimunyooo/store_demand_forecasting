from pydantic import BaseModel

class InventoryRequest(BaseModel):
    store: str
    product: str
    current_stock: float
    service_level: float = 0.95


class InventoryResponse(BaseModel):
    store: str
    product: str
    forecast_next_7_days: float
    current_stock: float
    service_level: float
    reorder_point: float
    recommended_order_qty: int
    stockout_probability: float
    days_of_cover: float
