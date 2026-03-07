import json
import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from agents.shared.config import DATA_DIR

logging.basicConfig(level=logging.INFO)

app = FastAPI(
    title="Enterprise AI Agents — Unified Platform",
    description=(
        "8 production-grade autonomous AI agents in a single API. "
        "Powered by DeepSeek LLM.\n\n"
        "| Agent | Tag | Key Endpoint |\n"
        "|---|---|---|\n"
        "| Algo Trading | Algo Trading | POST /trading/run-session |\n"
        "| AML/KYC | AML / KYC | POST /kyc/verify-identity |\n"
        "| Claims Processing | Claims Processing | POST /claims/submit-claim |\n"
        "| Clinical Decision Support | Clinical Decision | POST /clinical/assess |\n"
        "| Credit Underwriting | Credit Underwriting | POST /credit/underwrite |\n"
        "| Insurance Underwriting | Insurance Underwriting | POST /insurance/submit |\n"
        "| Pharmacy Management | Pharmacy | GET /pharmacy/inventory-assessment |\n"
        "| Procurement Negotiator | Procurement | POST /procurement/start-negotiation |"
    ),
    version="1.0.0",
)


# ─── System ──────────────────────────────────────────────────────────────────

@app.get("/health", tags=["System"])
def health():
    return {
        "status": "ok",
        "platform": "Enterprise AI Agents — Unified",
        "agents": [
            "algo_trading", "aml_kyc", "claims_processing", "clinical_decision",
            "credit_underwriting", "insurance_underwriting", "pharmacy", "procurement",
        ],
    }


# ─── 1. Algo Trading ─────────────────────────────────────────────────────────

@app.post("/trading/run-session", tags=["Algo Trading"])
def run_trading_session():
    """Run a BTC/USDT paper-trading session using EMA/RSI signals and Kelly sizing."""
    from agents.algo_trading.orchestrator import run
    try:
        return run(verbose=False)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─── 2. AML / KYC ────────────────────────────────────────────────────────────

class IdentityRequest(BaseModel):
    name: str
    dob: str
    id_number: str
    id_type: str = "Passport"
    biometric_score: float = 0.88
    liveness_passed: bool = True


@app.post("/kyc/verify-identity", tags=["AML / KYC"])
def verify_identity(request: IdentityRequest):
    """Screen an identity against sanctions/PEP lists and produce a KYC compliance report."""
    from agents.aml_kyc.orchestrator import run
    try:
        return run(request.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─── 3. Claims Processing ────────────────────────────────────────────────────

@app.post("/claims/submit-claim", tags=["Claims Processing"])
def submit_claim(claim: dict):
    """Run the full 6-step claims pipeline: plan → coverage → weather → fraud → payout → audit."""
    from agents.claims_processing.orchestrator import run
    try:
        return run(claim)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/claims/demo", tags=["Claims Processing"])
def claims_demo():
    """Run the claims pipeline against the bundled sample claim (food spoilage, Brisbane)."""
    from agents.claims_processing.orchestrator import run
    try:
        claim = json.loads((DATA_DIR / "sample_claim.json").read_text())
        return run(claim)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─── 4. Clinical Decision Support ────────────────────────────────────────────

@app.post("/clinical/assess", tags=["Clinical Decision"])
def clinical_assess(patient_bundle: dict):
    """Cardiology + Pharmacist sub-agents assess the patient bundle; orchestrator synthesizes."""
    from agents.clinical_decision.orchestrator import run
    try:
        return run(patient_bundle)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/clinical/demo", tags=["Clinical Decision"])
def clinical_demo():
    """Run the clinical assessment on the bundled mock FHIR patient (John Carter)."""
    from agents.clinical_decision.orchestrator import run
    try:
        bundle = json.loads((DATA_DIR / "mock_fhir_patient.json").read_text())
        return run(bundle)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─── 5. Credit Underwriting ──────────────────────────────────────────────────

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


@app.post("/credit/underwrite", tags=["Credit Underwriting"])
def underwrite(applicant: ApplicantRequest):
    """Score a micro-loan applicant and return APPROVE / REFER / REJECT with a narrative."""
    from agents.credit_underwriting.orchestrator import run
    try:
        return run(applicant.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─── 6. Insurance Underwriting ───────────────────────────────────────────────

class SubmissionRequest(BaseModel):
    submission_text: str


@app.post("/insurance/submit", tags=["Insurance Underwriting"])
def insurance_submit(request: SubmissionRequest):
    """Extract entities from an unstructured broker submission, triage, quote, and draft email."""
    from agents.insurance_underwriting.orchestrator import run
    try:
        return run(request.submission_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/insurance/demo", tags=["Insurance Underwriting"])
def insurance_demo():
    """Run the insurance pipeline on the bundled NovaTech cyber liability submission."""
    from agents.insurance_underwriting.orchestrator import run
    try:
        text = (DATA_DIR / "sample_submission.txt").read_text()
        return run(text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─── 7. Pharmacy Management ──────────────────────────────────────────────────

class QueryRequest(BaseModel):
    question: str


@app.get("/pharmacy/inventory-assessment", tags=["Pharmacy"])
def inventory_assessment():
    """Generate a full inventory status briefing with reorder alerts for all drug SKUs."""
    from agents.pharmacy.orchestrator import run_inventory_assessment
    try:
        return run_inventory_assessment()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/pharmacy/query", tags=["Pharmacy"])
def pharmacy_query(request: QueryRequest):
    """Answer a natural language question about current pharmacy inventory."""
    from agents.pharmacy.orchestrator import answer_query
    try:
        return {"answer": answer_query(request.question)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/pharmacy/replenishment-justification/{sku}", tags=["Pharmacy"])
def replenishment_justification(sku: str):
    """Generate a DSCSA-compliant replenishment justification document for a given SKU."""
    from agents.pharmacy.orchestrator import generate_replenishment_justification
    try:
        return generate_replenishment_justification(sku)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─── 8. Procurement Negotiator ───────────────────────────────────────────────

class NegotiationRequest(BaseModel):
    supplier_name: str
    current_price: float
    annual_spend: float
    category: str
    market_benchmark: float


@app.post("/procurement/start-negotiation", tags=["Procurement"])
def start_negotiation(request: NegotiationRequest):
    """Run a multi-round AI supplier negotiation with private BATNA strategy and injection guard."""
    from agents.procurement.orchestrator import run
    try:
        return run(request.supplier_name, request.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
