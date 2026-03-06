import json
import logging
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Dict, Any
from agent.llm_client import chat
from agent.tools.sanctions_screener import screen

logger = logging.getLogger(__name__)
DB_PATH = Path("logs/kyc_audit.db")

NARRATOR_SYSTEM = """You are a KYC Compliance Officer AI.
You receive the results of an automated identity verification process.
Write a structured, professional compliance report (4-6 sentences) that includes:
- Identity verification outcome
- Biometric check result
- Sanctions screening result
- Risk tier assignment and recommended action
Be formal, precise, and regulation-compliant. Output as JSON:
{"risk_tier": "LOW|MEDIUM|HIGH", "recommendation": "APPROVE|REVIEW|REJECT", "report": "..."}"""


def _init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.execute("""CREATE TABLE IF NOT EXISTS kyc_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT, applicant_name TEXT, risk_tier TEXT,
        recommendation TEXT, sanctions_result TEXT, report TEXT)""")
    conn.commit()
    conn.close()


def run(identity_data: Dict[str, Any]) -> Dict[str, Any]:
    logger.info(f"KYC process for: {identity_data.get('name')}")

    # Simulate OCR extraction (in real system: pytesseract)
    ocr_result = {
        "name": identity_data.get("name", "Unknown"),
        "dob": identity_data.get("dob", ""),
        "id_number": identity_data.get("id_number", ""),
        "id_type": identity_data.get("id_type", "Passport"),
        "ocr_confidence": 0.94,
    }

    # Simulate biometric check (in real system: DeepFace)
    biometric_result = {
        "match_score": identity_data.get("biometric_score", 0.88),
        "liveness_passed": identity_data.get("liveness_passed", True),
        "passed": identity_data.get("biometric_score", 0.88) >= 0.80,
    }

    # Sanctions screen
    sanctions = screen(ocr_result["name"], ocr_result["dob"])

    # Calculate base risk score (0-100)
    risk_score = 20
    if not biometric_result["passed"]:
        risk_score += 40
    if not biometric_result["liveness_passed"]:
        risk_score += 20
    if sanctions["result"] == "MATCH_FOUND":
        risk_score += 60
    risk_score = min(risk_score, 100)

    # LLM narration
    user_msg = f"""
Applicant: {ocr_result['name']} (DOB: {ocr_result['dob']})
OCR Result: Confidence {ocr_result['ocr_confidence']:.0%}, ID: {ocr_result['id_type']}
Biometric: Match Score {biometric_result['match_score']:.2f}, Liveness: {'PASS' if biometric_result['liveness_passed'] else 'FAIL'}
Sanctions: {sanctions['result']}, Matches: {sanctions['matches']}
Risk Score (0-100): {risk_score}

Generate compliance report.
"""
    raw = chat(NARRATOR_SYSTEM, user_msg)
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        parsed = {"risk_tier": "HIGH" if risk_score > 70 else "LOW", "recommendation": "REVIEW", "report": raw}

    # Log to SQLite
    _init_db()
    conn = sqlite3.connect(str(DB_PATH))
    conn.execute(
        "INSERT INTO kyc_log (timestamp, applicant_name, risk_tier, recommendation, sanctions_result, report) VALUES (?,?,?,?,?,?)",
        (datetime.utcnow().isoformat(), ocr_result["name"], parsed["risk_tier"],
         parsed["recommendation"], sanctions["result"], parsed["report"]),
    )
    conn.commit()
    conn.close()

    return {
        "applicant": ocr_result["name"],
        "risk_score": risk_score,
        "risk_tier": parsed["risk_tier"],
        "recommendation": parsed["recommendation"],
        "biometric": biometric_result,
        "sanctions": sanctions,
        "compliance_report": parsed["report"],
    }
