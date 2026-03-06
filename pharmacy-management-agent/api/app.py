import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent.orchestrator import run_inventory_assessment, answer_query, generate_replenishment_justification

logging.basicConfig(level=logging.INFO)
app = FastAPI(title="Pharmacy Management Agent API", version="1.0.0")


class QueryRequest(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"status": "ok", "service": "pharmacy-management-agent"}


@app.get("/inventory-assessment")
def inventory_assessment():
    try:
        return run_inventory_assessment()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/query")
def query_inventory(request: QueryRequest):
    try:
        return {"answer": answer_query(request.question)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/replenishment-justification/{sku}")
def replenishment_justification(sku: str):
    try:
        return generate_replenishment_justification(sku)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
