import logging
import json
from pathlib import Path
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")

if __name__ == "__main__":
    claim = json.loads(Path("data/sample_claim.json").read_text())
    print("\n" + "=" * 60)
    print("  CLAIMS PROCESSING AGENT - DeepSeek Powered")
    print("=" * 60)
    result = run(claim)
    print(f"\nClaim ID: {result['claim_id']}")
    print(f"Coverage: {result['coverage']['covered']}")
    print(f"Weather Confirmed: {result['weather_verification']['weather_event_confirmed']}")
    print(f"Fraud Verdict: {result['fraud_assessment']['verdict']}")
    print(f"Payout: ${result['payout_calculation']['approved_payout']}")
    print(f"\nAdjuster Summary:\n{result['audit_summary'].get('adjuster_summary', '')}")
    print(f"Recommended Action: {result['audit_summary'].get('recommended_action', '')}")
