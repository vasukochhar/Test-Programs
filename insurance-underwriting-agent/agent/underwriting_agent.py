import json
import logging
from typing import Dict, Any
from agent.llm_client import chat

logger = logging.getLogger(__name__)

EXTRACT_SYSTEM = """You are an expert insurance underwriting AI specialist.
Extract structured insurance entities from the submission text provided.
Return ONLY valid JSON with these fields:
{
  "insured_name": "",
  "industry": "",
  "annual_revenue": 0,
  "employees": 0,
  "line_of_business": "",
  "limit_requested": 0,
  "retention": 0,
  "mfa_enforced": true/false,
  "prior_claims_3yr": 0,
  "soc2_certified": true/false,
  "data_types": [],
  "broker_name": ""
}"""

TRIAGE_SYSTEM = """You are a senior insurance underwriter AI.
Given extracted submission entities, perform risk triage.
Output JSON:
{
  "risk_level": "LOW|MODERATE|HIGH|VERY_HIGH",
  "referral_triggers": [],
  "auto_decline": false,
  "triage_notes": "..."
}"""

QUOTE_SYSTEM = """You are an insurance quoting AI.
Generate a draft cyber liability quote based on submission details and risk triage.
Output JSON:
{
  "quoted_premium": 0,
  "quoted_limit": 0,
  "quoted_retention": 0,
  "coverage_conditions": [],
  "exclusions": [],
  "quote_commentary": "..."
}"""

EMAIL_SYSTEM = """You are a professional insurance underwriting communications AI.
Draft a short, professional email to the broker acknowledging the submission and next steps.
Be warm, specific, and professional. Under 150 words."""


def extract_entities(submission_text: str) -> Dict[str, Any]:
    raw = chat(EXTRACT_SYSTEM, f"Extract entities from:\n\n{submission_text}")
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"raw_extraction": raw}


def triage_risk(entities: Dict[str, Any]) -> Dict[str, Any]:
    raw = chat(TRIAGE_SYSTEM, f"Submission entities:\n{json.dumps(entities, indent=2)}")
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"risk_level": "HIGH", "triage_notes": raw}


def generate_quote(entities: Dict[str, Any], triage: Dict[str, Any]) -> Dict[str, Any]:
    raw = chat(QUOTE_SYSTEM, f"Entities:\n{json.dumps(entities)}\nTriage:\n{json.dumps(triage)}")
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"quote_commentary": raw}


def draft_broker_email(entities: Dict[str, Any], triage: Dict[str, Any]) -> str:
    return chat(EMAIL_SYSTEM, f"Insured: {entities.get('insured_name')}, Risk: {triage.get('risk_level')}, Broker: {entities.get('broker_name')}")
