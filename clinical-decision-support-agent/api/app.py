import json
import logging
from fastapi import FastAPI, HTTPException
from pathlib import Path
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO)
app = FastAPI(title="Clinical Decision Support Agent API", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok", "service": "clinical-decision-support-agent"}


@app.post("/cds-assess")
def cds_assess(patient_bundle: dict):
    try:
        result = run(patient_bundle)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/cds-assess/demo")
def cds_demo():
    """Run assessment on built-in mock patient."""
    data_path = Path("data/mock_fhir_patient.json")
    with open(data_path) as f:
        bundle = json.load(f)
    return run(bundle)
