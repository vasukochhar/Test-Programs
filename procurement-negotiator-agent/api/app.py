import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO)
app = FastAPI(title="Procurement Negotiator Agent API", version="1.0.0")


class NegotiationRequest(BaseModel):
    supplier_name: str
    current_price: float
    annual_spend: float
    category: str
    market_benchmark: float


@app.get("/health")
def health():
    return {"status": "ok", "service": "procurement-negotiator-agent"}


@app.post("/start-negotiation")
def start_negotiation(request: NegotiationRequest):
    try:
        return run(request.supplier_name, request.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
