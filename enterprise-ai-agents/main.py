import argparse
import json
import logging
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")

MENU = """
╔══════════════════════════════════════════════════════════════╗
║         ENTERPRISE AI AGENTS  —  Unified Platform           ║
║                   Powered by DeepSeek LLM                   ║
╠══════════════════════════════════════════════════════════════╣
║  [1]  Algo Trading Agent          (BTC/USDT paper trade)    ║
║  [2]  AML/KYC Compliance Agent    (identity screening)      ║
║  [3]  Claims Processing Agent     (insurance claims)        ║
║  [4]  Clinical Decision Support   (patient assessment)      ║
║  [5]  Credit Underwriting Agent   (loan decisions)          ║
║  [6]  Insurance Underwriting      (cyber liability quote)   ║
║  [7]  Pharmacy Management Agent   (inventory & reorder)     ║
║  [8]  Procurement Negotiator      (supplier negotiation)    ║
║  [0]  Run ALL agents demo                                   ║
║  [q]  Quit                                                  ║
╚══════════════════════════════════════════════════════════════╝"""


def run_algo_trading():
    from agents.algo_trading.orchestrator import run
    print("\n" + "=" * 60)
    print("  ALGO TRADING AGENT — DeepSeek Powered (Paper Mode)")
    print("=" * 60 + "\n")
    result = run(verbose=True)
    print(f"\nStatus: {result['status']}")
    print(f"Total Trades: {len(result.get('trades', []))}")
    if "daily_journal" in result:
        print(f"\nDaily Journal:\n{result['daily_journal']}")


def run_aml_kyc():
    from agents.aml_kyc.orchestrator import run
    print("\n" + "=" * 60)
    print("  AML/KYC COMPLIANCE AGENT — DeepSeek Powered")
    print("=" * 60 + "\n")
    applicants = [
        {"name": "Raj Sharma",    "dob": "1985-06-22", "id_number": "P123456",   "id_type": "Passport", "biometric_score": 0.92, "liveness_passed": True},
        {"name": "Viktor Petrov", "dob": "1972-03-15", "id_number": "RS789012",  "id_type": "ID Card",  "biometric_score": 0.87, "liveness_passed": True},
    ]
    for applicant in applicants:
        result = run(applicant)
        print(f"\nApplicant : {result['applicant']}")
        print(f"Risk Tier : {result['risk_tier']} (Score: {result['risk_score']})")
        print(f"Decision  : {result['recommendation']}")
        print(f"Sanctions : {result['sanctions']['result']}")
        print(f"\nReport:\n{result['compliance_report']}")
        print("-" * 50)


def run_claims():
    from agents.claims_processing.orchestrator import run
    from agents.shared.config import DATA_DIR
    print("\n" + "=" * 60)
    print("  CLAIMS PROCESSING AGENT — DeepSeek Powered")
    print("=" * 60)
    claim = json.loads((DATA_DIR / "sample_claim.json").read_text())
    result = run(claim)
    print(f"\nClaim ID          : {result['claim_id']}")
    print(f"Coverage          : {result['coverage']['covered']}")
    print(f"Weather Confirmed : {result['weather_verification']['weather_event_confirmed']}")
    print(f"Fraud Verdict     : {result['fraud_assessment']['verdict']}")
    print(f"Approved Payout   : ${result['payout_calculation']['approved_payout']}")
    print(f"\nAdjuster Summary:\n{result['audit_summary'].get('adjuster_summary', '')}")
    print(f"Recommended Action: {result['audit_summary'].get('recommended_action', '')}")


def run_clinical():
    from agents.clinical_decision.orchestrator import run
    from agents.shared.config import DATA_DIR
    print("\n" + "=" * 60)
    print("  CLINICAL DECISION SUPPORT AGENT — DeepSeek Powered")
    print("=" * 60 + "\n")
    bundle = json.loads((DATA_DIR / "mock_fhir_patient.json").read_text())
    result = run(bundle)
    print(f"Patient        : {result['patient_name']} ({result['patient_id']})")
    print(f"\nCardiology     : {json.dumps(result['cardiology_assessment'], indent=2)}")
    print(f"\nPharmacist     : {json.dumps(result['pharmacist_assessment'], indent=2)}")
    print(f"\nRecommendation : {json.dumps(result['clinical_recommendation'], indent=2)}")


def run_credit():
    from agents.credit_underwriting.orchestrator import run
    from agents.shared.config import DATA_DIR
    print("\n" + "=" * 60)
    print("  CREDIT UNDERWRITING AGENT — DeepSeek Powered")
    print("=" * 60 + "\n")
    applicants = json.loads((DATA_DIR / "sample_applicants.json").read_text())
    for applicant in applicants:
        result = run(applicant)
        print(f"\n{'-' * 50}")
        print(f"Applicant  : {result['applicant_name']} ({result['applicant_id']})")
        print(f"Decision   : {result['decision']}")
        print(f"C Score    : {result['creditworthiness_score']:.4f}")
        print(f"Pd         : {result['probability_of_default']:.4f}")
        print(f"DTI        : {result['dti']:.2%}")
        if result["rule_violations"]:
            print(f"Violations : {result['rule_violations']}")
        print(f"\nNarrative:\n{result['narrative']}")
    print("\nAll decisions logged to logs/decisions.db")


def run_insurance():
    from agents.insurance_underwriting.orchestrator import run
    from agents.shared.config import DATA_DIR
    print("\n" + "=" * 60)
    print("  INSURANCE UNDERWRITING AGENT — DeepSeek Powered")
    print("=" * 60)
    submission = (DATA_DIR / "sample_submission.txt").read_text()
    result = run(submission)
    print(f"\nEntities : {json.dumps(result['extracted_entities'], indent=2)}")
    print(f"\nTriage   : {json.dumps(result['risk_triage'], indent=2)}")
    print(f"\nQuote    : {json.dumps(result['draft_quote'], indent=2)}")
    print(f"\nBroker Email:\n{result['broker_email_draft']}")


def run_pharmacy():
    from agents.pharmacy.orchestrator import run_inventory_assessment, answer_query
    print("\n" + "=" * 60)
    print("  PHARMACY MANAGEMENT AGENT — DeepSeek Powered")
    print("=" * 60)

    print("\n[1] Running Inventory Assessment...")
    result = run_inventory_assessment()
    print(f"\nCritical Items : {result['critical_count']}")
    print(f"Reorder Now    : {result['reorder_now_count']}")
    print(f"\nBriefing:\n{result['briefing']}")
    for action in result.get("recommended_actions", []):
        print(f"  > {action}")

    print("\n[2] Natural Language Query...")
    question = "What is the current reorder status for Metformin?"
    print(f"Q: {question}")
    print(f"A: {answer_query(question)}")


def run_procurement():
    from agents.procurement.orchestrator import run
    print("\n" + "=" * 60)
    print("  PROCUREMENT NEGOTIATOR AGENT — DeepSeek Powered")
    print("=" * 60)
    spend_data = {
        "supplier_name": "Acme Office Supplies",
        "current_price": 12.50,
        "annual_spend": 75000,
        "category": "office-supplies",
        "market_benchmark": 10.80,
    }
    result = run(spend_data["supplier_name"], spend_data)
    print(f"\nStatus: {result['status']}")
    for r in result.get("session", {}).get("rounds", []):
        print(f"\n[Round {r['round']}]")
        print(f"Agent   : {r['agent_message']}")
        print(f"Supplier: {r.get('supplier_response', '')}")


RUNNERS = {
    "1": ("Algo Trading Agent",          run_algo_trading),
    "2": ("AML/KYC Compliance Agent",    run_aml_kyc),
    "3": ("Claims Processing Agent",     run_claims),
    "4": ("Clinical Decision Support",   run_clinical),
    "5": ("Credit Underwriting Agent",   run_credit),
    "6": ("Insurance Underwriting",      run_insurance),
    "7": ("Pharmacy Management Agent",   run_pharmacy),
    "8": ("Procurement Negotiator Agent",run_procurement),
}


def main():
    parser = argparse.ArgumentParser(description="Enterprise AI Agents — Unified Platform")
    parser.add_argument(
        "--agent",
        choices=["trading", "kyc", "claims", "clinical", "credit", "insurance", "pharmacy", "procurement"],
        help="Run a specific agent directly (skips the interactive menu)",
    )
    args = parser.parse_args()

    direct_map = {
        "trading": "1", "kyc": "2", "claims": "3", "clinical": "4",
        "credit": "5", "insurance": "6", "pharmacy": "7", "procurement": "8",
    }

    if args.agent:
        key = direct_map[args.agent]
        _, runner = RUNNERS[key]
        runner()
        return

    while True:
        print(MENU)
        choice = input("\nSelect an agent to run: ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            break
        elif choice == "0":
            for key in sorted(RUNNERS):
                name, runner = RUNNERS[key]
                print(f"\n{'#' * 60}\n# Running: {name}\n{'#' * 60}")
                try:
                    runner()
                except Exception as e:
                    print(f"[ERROR] {name} failed: {e}")
        elif choice in RUNNERS:
            name, runner = RUNNERS[choice]
            try:
                runner()
            except Exception as e:
                print(f"[ERROR] {name} failed: {e}")
        else:
            print("Invalid choice. Please enter 0-8 or q.")


if __name__ == "__main__":
    main()
