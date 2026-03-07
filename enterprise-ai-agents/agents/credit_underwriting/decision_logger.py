import json
import sqlite3
import logging
from datetime import datetime
from typing import Dict, Any
from agents.shared.config import LOGS_DIR

logger = logging.getLogger(__name__)
DB_PATH = LOGS_DIR / "decisions.db"


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.execute("""
        CREATE TABLE IF NOT EXISTS decisions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            applicant_id TEXT NOT NULL,
            decision TEXT NOT NULL,
            creditworthiness_score REAL,
            probability_of_default REAL,
            dti REAL,
            violations TEXT,
            narrative TEXT
        )
    """)
    conn.commit()
    conn.close()


def log_decision(
    applicant_id: str,
    decision: str,
    score_card: Dict[str, Any],
    violations: list,
    narrative: str,
):
    init_db()
    conn = sqlite3.connect(str(DB_PATH))
    conn.execute(
        """INSERT INTO decisions
           (timestamp, applicant_id, decision, creditworthiness_score,
            probability_of_default, dti, violations, narrative)
           VALUES (?,?,?,?,?,?,?,?)""",
        (
            datetime.utcnow().isoformat(),
            applicant_id,
            decision,
            score_card.get("creditworthiness_score"),
            score_card.get("probability_of_default"),
            score_card.get("dti"),
            json.dumps(violations),
            narrative,
        ),
    )
    conn.commit()
    conn.close()
    logger.info(f"Decision logged for {applicant_id}: {decision}")
