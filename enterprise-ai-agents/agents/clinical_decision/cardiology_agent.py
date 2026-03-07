import json
import logging
from typing import Dict, Any
from agents.shared.llm_client import chat, parse_json

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a specialist Cardiology AI sub-agent within a clinical decision support system.
You receive structured patient data (vitals, conditions, medications).
Analyze the cardiac risk factors and output a structured JSON assessment:
{"cardiac_risk_level": "LOW|MODERATE|HIGH", "findings": ["..."], "recommendations": ["..."]}
Be concise, evidence-based, and clinically accurate."""


def assess(patient_bundle: Dict[str, Any]) -> Dict[str, Any]:
    user_msg = f"""
Patient: {patient_bundle['patient']['name']}, Age: {_calc_age(patient_bundle['patient']['birthDate'])}
Conditions: {json.dumps(patient_bundle['conditions'])}
Observations: {json.dumps(patient_bundle['observations'])}
Medications: {json.dumps(patient_bundle['medications'])}

Provide cardiac risk assessment.
"""
    raw = chat(SYSTEM_PROMPT, user_msg)
    parsed = parse_json(raw)
    return parsed if parsed is not None else {"cardiac_risk_level": "UNKNOWN", "findings": [raw], "recommendations": []}


def _calc_age(birth_date: str) -> int:
    from datetime import date
    born = date.fromisoformat(birth_date)
    today = date.today()
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))
