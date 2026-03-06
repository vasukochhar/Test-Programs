import logging
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")

SAMPLE_APPLICANTS = [
    {"name": "Raj Sharma", "dob": "1985-06-22", "id_number": "P123456", "id_type": "Passport", "biometric_score": 0.92, "liveness_passed": True},
    {"name": "Viktor Petrov", "dob": "1972-03-15", "id_number": "RS789012", "id_type": "ID Card", "biometric_score": 0.87, "liveness_passed": True},
]

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("  AML/KYC COMPLIANCE AGENT - DeepSeek Powered")
    print("=" * 60 + "\n")
    for applicant in SAMPLE_APPLICANTS:
        result = run(applicant)
        print(f"\nApplicant  : {result['applicant']}")
        print(f"Risk Tier  : {result['risk_tier']} (Score: {result['risk_score']})")
        print(f"Decision   : {result['recommendation']}")
        print(f"Sanctions  : {result['sanctions']['result']}")
        print(f"\nReport:\n{result['compliance_report']}")
        print("-" * 50)
