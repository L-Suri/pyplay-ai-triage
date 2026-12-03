import json
from pathlib import Path


def load_json_file(file_path: str) -> dict:
    """Reads a JSON file and returns it as a Python dictionary."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Test data file not found: {file_path}")
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_delivered_order_ids(payload: dict) -> list[str]:
    """Filters orders and returns IDs only for DELIVERED orders."""
    orders = payload.get("orders", [])
    return [order["order_id"] for order in orders if order.get("status") == "DELIVERED"]


def calculate_delivered_revenue(payload: dict) -> float:
    """Calculates total spend across all DELIVERED orders (excluding CANCELLED)."""
    total = 0.0
    for order in payload.get("orders", []):
        if order.get("status") == "DELIVERED":
            for item in order.get("items", []):
                total += item["qty"] * item["price"]
    return round(total, 2)