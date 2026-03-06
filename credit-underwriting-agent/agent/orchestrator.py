import json
import logging
from typing import Dict, Any
from agent.llm_client import chat
from agent.tools.credit_scorer import score_applicant
from agent.tools.rules_checker import check_rules
from agent.decision_logger import log_decision
from agent.config_loader import settings

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a senior credit underwriting AI for a micro-lending platform.
You receive structured applicant data along with a quantitative risk scorecard.
Your job is to:
1. Determine the lending decision: APPROVE, REFER, or REJECT
2. Write a clear, concise, regulation-compliant narrative explaining the decision
3. If rejecting, cite specific reasons with data points
4. Be professional, fair, and free of discriminatory language.
Keep your response under 200 words. Respond in JSON format:
{"decision": "APPROVE|REJECT|REFER", "narrative": "..."}"""


def run(applicant: Dict[str, Any]) -> Dict[str, Any]:
    """
    Plan-Do-Observe orchestration loop for a single applicant.
    """
    logger.info(f"Underwriting applicant: {applicant['id']}")
    cfg = settings["underwriting"]

    # === PLAN: Score the applicant ===
    score_card = score_applicant(applicant)
    logger.info(f"Score card: {score_card}")

    # === DO: Check hard rules ===
    rule_result = check_rules(applicant, score_card)

    # === OBSERVE: Determine preliminary decision ===
    c = score_card["creditworthiness_score"]
    if not rule_result["passed"]:
        prelim_decision = "REJECT"
    elif c >= cfg["auto_approve_threshold"]:
        prelim_decision = "APPROVE"
    elif c <= cfg["auto_reject_threshold"]:
        prelim_decision = "REJECT"
    else:
        prelim_decision = "REFER"

    # === LLM: Generate explanation narrative ===
    user_msg = f"""
Applicant Data:
{json.dumps(applicant, indent=2)}

Risk Scorecard:
- Creditworthiness Score (C): {score_card['creditworthiness_score']}
- Probability of Default (Pd): {score_card['probability_of_default']}
- Debt-to-Income Ratio: {score_card['dti']:.2%}

Rule Violations:
{rule_result['violations'] if rule_result['violations'] else 'None'}

Preliminary Decision: {prelim_decision}

Generate the final decision and narrative.
"""
    raw_response = chat(SYSTEM_PROMPT, user_msg)

    try:
        parsed = json.loads(raw_response)
        final_decision = parsed.get("decision", prelim_decision)
        narrative = parsed.get("narrative", raw_response)
    except json.JSONDecodeError:
        final_decision = prelim_decision
        narrative = raw_response

    # === LOG: Immutable audit trail ===
    log_decision(
        applicant_id=applicant["id"],
        decision=final_decision,
        score_card=score_card,
        violations=rule_result["violations"],
        narrative=narrative,
    )

    return {
        "applicant_id": applicant["id"],
        "applicant_name": applicant["name"],
        "decision": final_decision,
        "creditworthiness_score": score_card["creditworthiness_score"],
        "probability_of_default": score_card["probability_of_default"],
        "dti": score_card["dti"],
        "rule_violations": rule_result["violations"],
        "narrative": narrative,
    }
