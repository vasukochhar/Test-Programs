import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO)
app = FastAPI(title="AML/KYC Compliance Agent API", version="1.0.0")


class IdentityRequest(BaseModel):
    name: str
    dob: str
    id_number: str
    id_type: str = "Passport"
    biometric_score: float = 0.88
    liveness_passed: bool = True


@app.get("/health")
def health():
    return {"status": "ok", "service": "aml-kyc-compliance-agent"}


@app.post("/verify-identity")
def verify_identity(request: IdentityRequest):
    try:
        return run(request.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
