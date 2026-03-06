import logging
import json
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")

SPEND_DATA = {
    "supplier_name": "Acme Office Supplies",
    "current_price": 12.50,
    "annual_spend": 75000,
    "category": "office-supplies",
    "market_benchmark": 10.80,
}

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("  PROCUREMENT NEGOTIATOR AGENT - DeepSeek Powered")
    print("=" * 60)
    result = run(SPEND_DATA["supplier_name"], SPEND_DATA)
    print(f"\nStatus: {result['status']}")
    for r in result.get("session", {}).get("rounds", []):
        print(f"\n[Round {r['round']}]")
        print(f"Agent  : {r['agent_message']}")
        print(f"Supplier: {r.get('supplier_response', '')}")
