import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from pathlib import Path


def test_submission_file_exists():
    assert Path("data/sample_submission.txt").exists()


def test_submission_has_content():
    content = Path("data/sample_submission.txt").read_text()
    assert len(content) > 100
    assert "Insured" in content or "INSURED" in content


def test_submission_has_limit():
    content = Path("data/sample_submission.txt").read_text()
    assert "Limit" in content or "LIMIT" in content


def test_submission_has_broker():
    content = Path("data/sample_submission.txt").read_text()
    assert "Broker" in content or "BROKER" in content
