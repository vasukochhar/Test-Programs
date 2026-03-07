import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

MOCK_BUNDLE = {
    "patient": {"id": "P001", "name": "John Carter", "birthDate": "1968-04-12", "gender": "male"},
    "conditions": [
        {"code": "I10", "display": "Hypertension", "system": "ICD-10"},
    ],
    "observations": [
        {"type": "heart_rate",    "value": 108,  "unit": "bpm",    "date": "2026-03-06"},
        {"type": "blood_glucose", "value": 13.2, "unit": "mmol/L", "date": "2026-03-06"},
    ],
    "medications": [
        {"name": "Metformin", "dose": "500mg", "frequency": "twice daily", "route": "oral"},
        {"name": "Warfarin",  "dose": "5mg",   "frequency": "once daily",  "route": "oral"},
    ],
}


def test_bundle_has_patient():
    assert "patient" in MOCK_BUNDLE
    assert MOCK_BUNDLE["patient"]["id"] == "P001"


def test_bundle_has_medications():
    assert len(MOCK_BUNDLE["medications"]) >= 2


def test_bundle_has_observations():
    obs_types = [o["type"] for o in MOCK_BUNDLE["observations"]]
    assert "heart_rate" in obs_types


def test_bundle_has_conditions():
    assert len(MOCK_BUNDLE["conditions"]) > 0
    assert "code" in MOCK_BUNDLE["conditions"][0]
