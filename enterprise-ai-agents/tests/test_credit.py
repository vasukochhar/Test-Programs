import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from agents.credit_underwriting.credit_scorer import calculate_dti, calculate_creditworthiness_score, score_applicant
from agents.credit_underwriting.rules_checker import check_rules

GOOD_APPLICANT = {
    "id": "TEST-001",
    "name": "Test User",
    "age": 30,
    "loan_amount": 1000,
    "loan_term_months": 12,
    "annual_income": 60000,
    "monthly_debt_payments": 500,
    "credit_score": 720,
    "employment_status": "employed",
    "employment_years": 5,
    "payment_history_missed": 0,
    "bank_balance": 8000,
    "purpose": "education",
}

BAD_APPLICANT = {
    "id": "TEST-002",
    "name": "Risk User",
    "age": 40,
    "loan_amount": 4000,
    "loan_term_months": 12,
    "annual_income": 18000,
    "monthly_debt_payments": 1200,
    "credit_score": 510,
    "employment_status": "employed",
    "employment_years": 0,
    "payment_history_missed": 6,
    "bank_balance": 100,
    "purpose": "general",
}


def test_dti_calculation():
    dti = calculate_dti(GOOD_APPLICANT)
    expected = 500 / (60000 / 12)
    assert abs(dti - expected) < 0.001


def test_creditworthiness_good_applicant():
    c = calculate_creditworthiness_score(GOOD_APPLICANT)
    assert 0.5 < c <= 1.0, "Good applicant should have high creditworthiness"


def test_creditworthiness_bad_applicant():
    c = calculate_creditworthiness_score(BAD_APPLICANT)
    assert c < 0.5, "Risky applicant should have low creditworthiness"


def test_score_applicant_returns_all_fields():
    result = score_applicant(GOOD_APPLICANT)
    assert "creditworthiness_score" in result
    assert "probability_of_default" in result
    assert "dti" in result


def test_rules_pass_good_applicant():
    score_card = score_applicant(GOOD_APPLICANT)
    result = check_rules(GOOD_APPLICANT, score_card)
    assert result["passed"] is True
    assert result["violations"] == []


def test_rules_fail_bad_applicant():
    score_card = score_applicant(BAD_APPLICANT)
    result = check_rules(BAD_APPLICANT, score_card)
    assert result["passed"] is False
    assert len(result["violations"]) > 0
