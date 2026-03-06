import json
import logging
from typing import Dict, Any
from agent.sub_agents import cardiology_agent, pharmacist_agent
from agent.llm_client import chat

logger = logging.getLogger(__name__)

SYNTHESIS_SYSTEM = """You are the chief Clinical Decision Support AI orchestrator.
You receive assessments from two specialist sub-agents (Cardiology and Pharmacist)
along with raw patient data. Synthesize this into a cohesive clinical recommendation
for the attending clinician. Output JSON:
{
  "urgency": "ROUTINE|URGENT|CRITICAL",
  "priority_actions": ["..."],
  "clinical_summary": "...",
  "follow_up_recommended": true/false
}
Be concise (under 250 words), evidence-based, and actionable."""


def run(patient_bundle: Dict[str, Any]) -> Dict[str, Any]:
    logger.info(f"CDS assessment for patient: {patient_bundle['patient']['id']}")

    # Sub-agent assessments
    cardiology_result = cardiology_agent.assess(patient_bundle)
    pharmacist_result = pharmacist_agent.assess(patient_bundle)

    # Synthesis via DeepSeek
    user_msg = f"""
Patient: {patient_bundle['patient']['name']}
Cardiology Assessment: {json.dumps(cardiology_result)}
Pharmacist Assessment: {json.dumps(pharmacist_result)}
Raw Observations: {json.dumps(patient_bundle['observations'])}
Conditions: {json.dumps(patient_bundle['conditions'])}

Synthesize into a final clinical recommendation.
"""
    raw = chat(SYNTHESIS_SYSTEM, user_msg)
    try:
        synthesis = json.loads(raw)
    except json.JSONDecodeError:
        synthesis = {"urgency": "UNKNOWN", "clinical_summary": raw, "priority_actions": []}

    return {
        "patient_id": patient_bundle["patient"]["id"],
        "patient_name": patient_bundle["patient"]["name"],
        "cardiology_assessment": cardiology_result,
        "pharmacist_assessment": pharmacist_result,
        "clinical_recommendation": synthesis,
    }
