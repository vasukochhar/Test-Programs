import json
import logging
from typing import Dict, Any
from agent.llm_client import chat

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a specialist Clinical Pharmacist AI sub-agent within a clinical decision support system.
You receive a patient's active medication list and conditions.
Your job:
1. Check for clinically significant drug-drug interactions
2. Check for drug-disease contraindications
3. Suggest dose optimization if needed
Output structured JSON:
{"interaction_risk": "NONE|LOW|MODERATE|HIGH", "interactions_found": ["..."], "recommendations": ["..."]}
Be concise and clinically precise."""


def assess(patient_bundle: Dict[str, Any]) -> Dict[str, Any]:
    user_msg = f"""
Patient Conditions: {json.dumps(patient_bundle['conditions'])}
Active Medications: {json.dumps(patient_bundle['medications'])}

Identify any drug-drug interactions or contraindications.
"""
    raw = chat(SYSTEM_PROMPT, user_msg)
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"interaction_risk": "UNKNOWN", "interactions_found": [raw], "recommendations": []}
