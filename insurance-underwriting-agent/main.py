import logging
import json
from pathlib import Path
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")

if __name__ == "__main__":
    submission = Path("data/sample_submission.txt").read_text()
    print("\n" + "=" * 60)
    print("  INSURANCE UNDERWRITING AGENT - DeepSeek Powered")
    print("=" * 60)
    result = run(submission)
    print(f"\nEntities: {json.dumps(result['extracted_entities'], indent=2)}")
    print(f"\nTriage: {json.dumps(result['risk_triage'], indent=2)}")
    print(f"\nQuote: {json.dumps(result['draft_quote'], indent=2)}")
    print(f"\nBroker Email:\n{result['broker_email_draft']}")
