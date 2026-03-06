import logging
import json
from fastapi import FastAPI, HTTPException
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO)
app = FastAPI(title="Claims Processing Agent API", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok", "service": "claims-processing-agent"}


@app.post("/submit-claim")
def submit_claim(claim: dict):
    try:
        return run(claim)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/submit-claim/demo")
def demo():
    from pathlib import Path
    claim = json.loads(Path("data/sample_claim.json").read_text())
    return run(claim)
