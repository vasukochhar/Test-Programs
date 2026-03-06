import logging
from typing import Dict, Any, List
from agent.config_loader import settings

logger = logging.getLogger(__name__)


def check_rules(applicant: Dict[str, Any], score_card: Dict[str, Any]) -> Dict[str, Any]:
    """
    Enforce hard underwriting rules. Returns pass/fail with list of violations.
    """
    violations: List[str] = []
    cfg = settings["underwriting"]

    if score_card["dti"] > cfg["max_dti"]:
        violations.append(
            f"DTI {score_card['dti']:.2%} exceeds maximum allowed {cfg['max_dti']:.2%}"
        )
    if score_card["credit_score"] < cfg["min_credit_score"]:
        violations.append(
            f"Credit score {score_card['credit_score']} below minimum {cfg['min_credit_score']}"
        )
    if applicant["loan_amount"] > cfg["max_loan_amount"]:
        violations.append(
            f"Loan amount ${applicant['loan_amount']} exceeds maximum ${cfg['max_loan_amount']}"
        )
    if applicant["employment_status"] not in ("employed", "self-employed"):
        violations.append("Applicant must have verifiable employment status")

    return {
        "passed": len(violations) == 0,
        "violations": violations,
    }
