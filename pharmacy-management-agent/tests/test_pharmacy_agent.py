import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pandas as pd
from agent.demand_forecaster import load_catalog, forecast_demand, compute_reorder_status


def test_load_catalog():
    catalog = load_catalog()
    assert len(catalog) > 0
    assert "drug_name" in catalog.columns
    assert "avg_daily_units" in catalog.columns


def test_forecast_demand():
    catalog = load_catalog()
    forecasts = forecast_demand(catalog, days=14)
    assert len(forecasts) == len(catalog)
    assert all("forecast_units" in f for f in forecasts)
    assert all(f["forecast_units"] > 0 for f in forecasts)


def test_reorder_status_has_all_fields():
    catalog = load_catalog()
    forecast = forecast_demand(catalog, days=14)
    status = compute_reorder_status(forecast)
    assert all("reorder_status" in s for s in status)
    assert all(s["reorder_status"] in ("OK", "REORDER_NOW", "CRITICAL") for s in status)


def test_days_remaining_positive():
    catalog = load_catalog()
    forecast = forecast_demand(catalog, days=14)
    status = compute_reorder_status(forecast)
    assert all(s["days_remaining_stock"] >= 0 for s in status)
