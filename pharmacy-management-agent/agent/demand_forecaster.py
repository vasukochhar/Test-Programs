import pandas as pd
import logging
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


def load_catalog(path: str = "data/sku_catalog.csv") -> pd.DataFrame:
    return pd.read_csv(path)


def forecast_demand(catalog: pd.DataFrame, days: int = 14) -> List[Dict[str, Any]]:
    """Simple demand forecast using avg_daily_units with ±10% variance for demo."""
    import random
    random.seed(42)
    forecasts = []
    for _, row in catalog.iterrows():
        base = row["avg_daily_units"]
        # Simulate seasonal variance
        forecasted = round(base * (1 + random.uniform(-0.1, 0.2)) * days)
        forecasts.append({
            "sku": row["sku"],
            "drug_name": row["drug_name"],
            "forecast_units": forecasted,
            "forecast_days": days,
            "current_stock": int(row["current_stock"]),
            "temperature_sensitive": bool(row["temperature_sensitive"]),
        })
    return forecasts


def compute_reorder_status(forecast: List[Dict[str, Any]], safety_days: int = 7, alert_days: int = 3, avg_daily_col: pd.Series = None) -> List[Dict[str, Any]]:
    results = []
    for item in forecast:
        days_remaining = item["current_stock"] / (item["forecast_units"] / item["forecast_days"]) if item["forecast_units"] > 0 else 999
        if days_remaining <= alert_days:
            status = "CRITICAL"
        elif days_remaining <= safety_days:
            status = "REORDER_NOW"
        else:
            status = "OK"
        results.append({
            **item,
            "days_remaining_stock": round(days_remaining, 1),
            "reorder_status": status,
        })
    return results
