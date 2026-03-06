import logging
from pathlib import Path
from agent.underwriting_agent import extract_entities, triage_risk, generate_quote, draft_broker_email

logger = logging.getLogger(__name__)


def run(submission_text: str) -> dict:
    logger.info("Running insurance underwriting agent...")

    # Plan: Extract → Triage → Quote → Email
    entities = extract_entities(submission_text)
    triage = triage_risk(entities)
    quote = generate_quote(entities, triage)
    email = draft_broker_email(entities, triage)

    return {
        "extracted_entities": entities,
        "risk_triage": triage,
        "draft_quote": quote,
        "broker_email_draft": email,
    }
