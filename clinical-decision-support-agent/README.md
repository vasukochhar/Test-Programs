# Clinical Decision Support Agent

LLM-powered FHIR-native diagnostic assistant using DeepSeek multi-agent coordination across Cardiology and Pharmacist sub-agents.

## Setup
```bash
pip install -r requirements.txt
```

## Run CLI
```bash
python main.py
```

## Run API
```bash
uvicorn api.app:app --reload
# Demo: GET http://localhost:8000/cds-assess/demo
```

## Run Tests
```bash
pytest tests/ -v
```
