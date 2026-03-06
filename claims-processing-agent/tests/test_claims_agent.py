import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from pathlib import Path
from agent.orchestrator import run_coverage_check, run_weather_check, run_payout_calc

SAMPLE_CLAIM = {
    "claim_id": "CLM-TEST-001",
    "policy_number": "POL-001",
    "insured_name": "Test User",
    "claim_type": "food_spoilage",
    "incident_date": "2026-02-28",
    "incident_location": {"city": "Brisbane", "state": "QLD", "country": "AU"},
    "claimed_amount": 340.00,
    "description": "Power outage caused food spoilage.",
    "policy": {
        "coverage_types": ["food_spoilage"],
        "food_spoilage_limit": 500,
        "deductible": 50,
        "active": True,
    },
}


def test_coverage_check_covered():
    result = run_coverage_check(SAMPLE_CLAIM)
    assert result["covered"] is True


def test_coverage_check_not_covered():
    claim = {**SAMPLE_CLAIM, "claim_type": "earthquake"}
    result = run_coverage_check(claim)
    assert result["covered"] is False


def test_weather_check_match():
    result = run_weather_check(SAMPLE_CLAIM)
    assert result["weather_event_confirmed"] is True


def test_payout_calc():
    coverage = {"limit": 500, "deductible": 50}
    result = run_payout_calc(SAMPLE_CLAIM, coverage)
    assert result["approved_payout"] == 290.00
