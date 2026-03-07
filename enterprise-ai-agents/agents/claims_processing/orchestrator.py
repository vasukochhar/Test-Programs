import json
import logging
from typing import Dict, Any
from agents.shared.llm_client import chat, parse_json
from agents.shared.config import DATA_DIR

logger = logging.getLogger(__name__)

PLANNER_SYSTEM = """You are a Claims Workflow Planner AI.
Given a claim submission, identify all verification steps needed and output them as a JSON plan:
{"steps": ["verify_coverage", "check_weather", "fraud_check", "calculate_payout", "write_audit"]}
Be precise and only include necessary steps."""

FRAUD_SYSTEM = """You are a Claims Fraud Detection AI.
Analyze the claim description for inconsistencies, implausibilities, or suspicious language.
Output JSON: {"fraud_score": 0-100, "flags": [], "verdict": "CLEAN|SUSPICIOUS|HIGH_RISK"}"""

AUDIT_SYSTEM = """You are a Claims Audit AI writing a summary for a human adjuster.
Write a clear, professional 5-7 sentence summary covering:
- Claim details and coverage status
- Weather event verification
- Fraud assessment
- Calculated payout recommendation
- Any flags for the adjuster's attention
Output JSON: {"adjuster_summary": "...", "recommended_action": "APPROVE|REVIEW|REJECT"}"""


def run_planner(claim: Dict[str, Any]) -> Dict[str, Any]:
    raw = chat(PLANNER_SYSTEM, f"Claim: {json.dumps(claim)}")
    parsed = parse_json(raw)
    return parsed if parsed is not None else {"steps": ["verify_coverage", "check_weather", "fraud_check", "calculate_payout", "write_audit"]}


def run_coverage_check(claim: Dict[str, Any]) -> Dict[str, Any]:
    policy = claim.get("policy", {})
    covered = claim["claim_type"] in policy.get("coverage_types", [])
    return {
        "covered": covered,
        "policy_number": claim["policy_number"],
        "limit": policy.get("food_spoilage_limit", 0),
        "deductible": policy.get("deductible", 0),
        "active": policy.get("active", False),
    }


def run_weather_check(claim: Dict[str, Any]) -> Dict[str, Any]:
    with open(DATA_DIR / "weather_events.json") as f:
        events = json.load(f)
    city = claim["incident_location"]["city"]
    date = claim["incident_date"]
    match = next((e for e in events if e["city"] == city and e["date"] == date), None)
    return {
        "weather_event_confirmed": match is not None,
        "event_details": match,
    }


def run_fraud_check(claim: Dict[str, Any]) -> Dict[str, Any]:
    raw = chat(FRAUD_SYSTEM, f"Claim description: {claim['description']}\nClaimed Amount: ${claim['claimed_amount']}")
    parsed = parse_json(raw)
    return parsed if parsed is not None else {"fraud_score": 20, "flags": [], "verdict": "CLEAN"}


def run_payout_calc(claim: Dict[str, Any], coverage: Dict[str, Any]) -> Dict[str, Any]:
    claimed = claim["claimed_amount"]
    limit = coverage["limit"]
    deductible = coverage["deductible"]
    payout = max(0, min(claimed, limit) - deductible)
    return {"claimed_amount": claimed, "approved_payout": round(payout, 2), "deductible_applied": deductible}


def run_audit_agent(claim: Dict[str, Any], coverage: Dict[str, Any], weather: Dict[str, Any], fraud: Dict[str, Any], payout: Dict[str, Any]) -> Dict[str, Any]:
    user_msg = f"""
Claim ID: {claim['claim_id']}
Insured: {claim['insured_name']}
Claim Type: {claim['claim_type']} for ${claim['claimed_amount']}
Coverage Check: {json.dumps(coverage)}
Weather Verified: {weather['weather_event_confirmed']}
Fraud Assessment: {json.dumps(fraud)}
Payout Calculation: {json.dumps(payout)}
"""
    raw = chat(AUDIT_SYSTEM, user_msg)
    parsed = parse_json(raw)
    return parsed if parsed is not None else {"adjuster_summary": raw, "recommended_action": "REVIEW"}


def run(claim: Dict[str, Any]) -> Dict[str, Any]:
    logger.info(f"Processing claim {claim['claim_id']}")

    plan = run_planner(claim)
    coverage = run_coverage_check(claim)
    weather = run_weather_check(claim)
    fraud = run_fraud_check(claim)
    payout = run_payout_calc(claim, coverage) if coverage["covered"] else {"approved_payout": 0}
    audit = run_audit_agent(claim, coverage, weather, fraud, payout)

    return {
        "claim_id": claim["claim_id"],
        "workflow_plan": plan,
        "coverage": coverage,
        "weather_verification": weather,
        "fraud_assessment": fraud,
        "payout_calculation": payout,
        "audit_summary": audit,
        "final_status": "PENDING_ADJUSTER_APPROVAL",
    }
