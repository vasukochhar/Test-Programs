import logging
from fastapi import FastAPI
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO)
app = FastAPI(title="Algo Trading Agent API", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok", "service": "algo-trading-agent"}


@app.post("/run-session")
def run_session():
    return run(verbose=False)
