import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from agents.aml_kyc.sanctions_screener import screen, _name_similarity


def test_name_similarity_exact():
    sim = _name_similarity("Viktor Petrov", "Viktor Petrov")
    assert sim == 1.0


def test_name_similarity_partial():
    sim = _name_similarity("Viktor Petrov", "Viktor Smith")
    assert 0.0 < sim < 1.0


def test_sanctions_clear():
    result = screen("John Doe", "1990-01-01")
    assert result["result"] == "CLEAR"
    assert result["matches_found"] == 0


def test_sanctions_match():
    result = screen("Viktor Petrov", "1972-03-15")
    assert result["result"] == "MATCH_FOUND"
    assert result["matches_found"] > 0


def test_sanctions_result_structure():
    result = screen("Jane Doe", "1985-06-15")
    assert "screened_name" in result
    assert "result" in result
    assert "matches" in result
