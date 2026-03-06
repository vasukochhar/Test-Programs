import math
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


def calculate_dti(applicant: Dict[str, Any]) -> float:
    """Calculate Debt-to-Income ratio."""
    monthly_income = applicant["annual_income"] / 12
    dti = applicant["monthly_debt_payments"] / monthly_income if monthly_income > 0 else 1.0
    return round(dti, 4)


def calculate_creditworthiness_score(applicant: Dict[str, Any]) -> float:
    """
    Logistic-regression-style creditworthiness score C in [0, 1].
    Higher = more creditworthy.
    """
    dti = calculate_dti(applicant)
    credit_score_norm = (applicant["credit_score"] - 300) / (850 - 300)
    emp_years_norm = min(applicant["employment_years"] / 10, 1.0)
    missed_payments_penalty = applicant["payment_history_missed"] * 0.08
    balance_norm = min(applicant["bank_balance"] / 10000, 1.0)
    employed_bonus = 0.05 if applicant["employment_status"] == "employed" else 0.0

    # Weighted linear combination fed into logistic function
    z = (
        -2.5 * dti
        + 2.0 * credit_score_norm
        + 0.8 * emp_years_norm
        - missed_payments_penalty
        + 0.5 * balance_norm
        + employed_bonus
        - 0.5  # intercept
    )
    c = 1 / (1 + math.exp(-z))
    return round(c, 4)


def calculate_probability_of_default(creditworthiness: float) -> float:
    """Pd is the inverse of creditworthiness for this simplified model."""
    return round(1.0 - creditworthiness, 4)


def score_applicant(applicant: Dict[str, Any]) -> Dict[str, Any]:
    """Full scoring pipeline, returns score card."""
    dti = calculate_dti(applicant)
    c = calculate_creditworthiness_score(applicant)
    pd = calculate_probability_of_default(c)
    return {
        "applicant_id": applicant["id"],
        "creditworthiness_score": c,
        "probability_of_default": pd,
        "dti": dti,
        "credit_score": applicant["credit_score"],
        "employment_status": applicant["employment_status"],
        "loan_amount": applicant["loan_amount"],
    }
