import json
import logging
from pathlib import Path
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")


def main():
    data_path = Path("data/mock_fhir_patient.json")
    with open(data_path) as f:
        bundle = json.load(f)

    print("\n" + "=" * 60)
    print("  CLINICAL DECISION SUPPORT AGENT - DeepSeek Powered")
    print("=" * 60 + "\n")

    result = run(bundle)
    print(f"Patient       : {result['patient_name']} ({result['patient_id']})")
    print(f"\nCardiology    : {result['cardiology_assessment']}")
    print(f"\nPharmacist    : {result['pharmacist_assessment']}")
    print(f"\nRecommendation: {json.dumps(result['clinical_recommendation'], indent=2)}")


if __name__ == "__main__":
    main()
