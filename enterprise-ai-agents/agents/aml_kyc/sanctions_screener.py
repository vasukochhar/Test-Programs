import json
import logging
from typing import Dict, Any
from agents.shared.config import DATA_DIR

logger = logging.getLogger(__name__)
SANCTIONS_PATH = DATA_DIR / "sanctions_list.json"


def _name_similarity(a: str, b: str) -> float:
    """Simple token-overlap similarity."""
    a_tokens = set(a.lower().split())
    b_tokens = set(b.lower().split())
    if not a_tokens or not b_tokens:
        return 0.0
    return len(a_tokens & b_tokens) / len(a_tokens | b_tokens)


def screen(name: str, dob: str) -> Dict[str, Any]:
    with open(SANCTIONS_PATH) as f:
        watchlist = json.load(f)

    matches = []
    for entry in watchlist:
        sim = _name_similarity(name, entry["name"])
        dob_match = entry["dob"] == dob
        if sim > 0.5 or (sim > 0.3 and dob_match):
            matches.append({
                "matched_name": entry["name"],
                "similarity": round(sim, 2),
                "list": entry["list"],
                "reason": entry["reason"],
                "dob_match": dob_match,
            })

    return {
        "screened_name": name,
        "screened_dob": dob,
        "matches_found": len(matches),
        "matches": matches,
        "result": "MATCH_FOUND" if matches else "CLEAR",
    }
