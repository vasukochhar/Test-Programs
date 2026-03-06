import json
import sys
import logging
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
import argparse
from pathlib import Path
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(description="Credit Underwriting Agent")
    parser.add_argument(
        "--applicant",
        default="data/sample_applicants.json",
        help="Path to applicant JSON file",
    )
    parser.add_argument("--id", default=None, help="Process only a specific applicant ID")
    args = parser.parse_args()

    data_path = Path(args.applicant)
    if not data_path.exists():
        logger.error(f"Data file not found: {data_path}")
        sys.exit(1)

    with open(data_path) as f:
        applicants = json.load(f)

    if args.id:
        applicants = [a for a in applicants if a["id"] == args.id]

    print("\n" + "=" * 60)
    print("  CREDIT UNDERWRITING AGENT - DeepSeek Powered")
    print("=" * 60 + "\n")

    for applicant in applicants:
        result = run(applicant)
        print(f"\n{'-'*50}".encode('utf-8', errors='replace').decode('utf-8'))
        print(f"Applicant : {result['applicant_name']} ({result['applicant_id']})")
        print(f"Decision  : {result['decision']}")
        print(f"C Score   : {result['creditworthiness_score']:.4f}")
        print(f"Pd        : {result['probability_of_default']:.4f}")
        print(f"DTI       : {result['dti']:.2%}")
        if result["rule_violations"]:
            print(f"Violations: {result['rule_violations']}")
        print(f"\nNarrative:\n{result['narrative']}")

    print("\n" + "=" * 60)
    print("All decisions logged to logs/decisions.db")


if __name__ == "__main__":
    main()
