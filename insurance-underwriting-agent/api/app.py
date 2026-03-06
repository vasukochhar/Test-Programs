import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO)
app = FastAPI(title="Insurance Underwriting Agent API", version="1.0.0")


class SubmissionRequest(BaseModel):
    submission_text: str


@app.get("/health")
def health():
    return {"status": "ok", "service": "insurance-underwriting-agent"}


@app.post("/submit")
def submit(request: SubmissionRequest):
    try:
        return run(request.submission_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/submit/demo")
def demo():
    from pathlib import Path
    text = Path("data/sample_submission.txt").read_text()
    return run(text)
