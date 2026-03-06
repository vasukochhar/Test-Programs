import json
import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO)
app = FastAPI(title="Credit Underwriting Agent API", version="1.0.0")


class ApplicantRequest(BaseModel):
    id: str
    name: str
    age: int
    loan_amount: float
    loan_term_months: int
    annual_income: float
    monthly_debt_payments: float
    credit_score: int
    employment_status: str
    employment_years: float
    payment_history_missed: int
    bank_balance: float
    purpose: Optional[str] = "general"


@app.get("/health")
def health():
    return {"status": "ok", "service": "credit-underwriting-agent"}


@app.post("/underwrite")
def underwrite(applicant: ApplicantRequest):
    try:
        result = run(applicant.model_dump())
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
