import json
import logging
from typing import Any, Dict, List
from agents.shared.llm_client import chat, parse_json
from agents.pharmacy.demand_forecaster import load_catalog, forecast_demand, compute_reorder_status

logger = logging.getLogger(__name__)

NARRATOR_SYSTEM = """You are a Pharmacy Inventory Management AI.
You receive inventory status data for multiple drug SKUs.
Write a concise, professional inventory briefing for pharmacy staff (5-8 sentences).
Highlight critical shortages, reorder urgencies, and temperature-sensitive items needing attention.
Also provide 2-3 prioritized recommended actions.
Output JSON: {"briefing": "...", "recommended_actions": ["...", "..."]}"""

QUERY_SYSTEM = """You are a Pharmacy Inventory Query AI assistant.
You have access to real-time inventory status data provided below.
Answer the pharmacist's natural language question concisely and accurately based on the data.
Be specific with numbers. If an item is not in the data, say so."""

JUSTIFICATION_SYSTEM = """You are a DSCSA-compliant pharmacy replenishment AI.
Generate a formal, audit-ready replenishment justification for the given SKU.
Include: demand forecast basis, current stock level, service level target, and regulatory basis.
Output JSON: {"justification": "...", "reorder_qty_recommended": 0}"""


def run_inventory_assessment() -> Dict[str, Any]:
    catalog = load_catalog()
    forecast = forecast_demand(catalog)
    status = compute_reorder_status(forecast)

    critical = [s for s in status if s["reorder_status"] == "CRITICAL"]
    reorder_now = [s for s in status if s["reorder_status"] == "REORDER_NOW"]

    user_msg = f"""
Inventory Status Summary:
- Total SKUs: {len(status)}
- Critical (≤3 days stock): {len(critical)} items
- Reorder Now (≤7 days): {len(reorder_now)} items
- Temperature Sensitive: {sum(1 for s in status if s['temperature_sensitive'])} items

Critical Items: {json.dumps(critical[:3])}
Reorder Items: {json.dumps(reorder_now[:3])}
"""
    raw = chat(NARRATOR_SYSTEM, user_msg)
    narration = parse_json(raw)
    if narration is None:
        narration = {"briefing": raw, "recommended_actions": []}

    return {
        "inventory_status": status,
        "critical_count": len(critical),
        "reorder_now_count": len(reorder_now),
        "briefing": narration.get("briefing", ""),
        "recommended_actions": narration.get("recommended_actions", []),
    }


def answer_query(question: str) -> str:
    catalog = load_catalog()
    forecast = forecast_demand(catalog)
    status = compute_reorder_status(forecast)
    context = json.dumps(status, indent=2)
    return chat(QUERY_SYSTEM + f"\n\nInventory Data:\n{context}", question)


def generate_replenishment_justification(sku: str) -> Dict[str, Any]:
    catalog = load_catalog()
    forecast = forecast_demand(catalog)
    status = compute_reorder_status(forecast)
    item = next((s for s in status if s["sku"] == sku), None)
    if not item:
        return {"error": f"SKU {sku} not found"}
    raw = chat(JUSTIFICATION_SYSTEM, f"SKU Data: {json.dumps(item)}")
    parsed = parse_json(raw)
    return parsed if parsed is not None else {"justification": raw, "reorder_qty_recommended": 0}
