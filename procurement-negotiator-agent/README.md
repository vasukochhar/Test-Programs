# Procurement Negotiator Agent

LLM-powered two-phase autonomous supplier negotiator using DeepSeek. Features BATNA analysis, multi-round dialogue, and prompt injection protection.

## Setup & Run
```bash
pip install -r requirements.txt
python main.py
uvicorn api.app:app --reload  # POST http://localhost:8000/start-negotiation
pytest tests/ -v
```
