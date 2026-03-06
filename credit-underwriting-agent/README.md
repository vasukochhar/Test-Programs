# Credit Underwriting Agent

An LLM-powered autonomous credit underwriting agent for micro-lending platforms. Uses DeepSeek as the core reasoning engine with a logistic-regression credit scoring model.

## Folder Structure
```
credit-underwriting-agent/
├── config/settings.yaml      # Configuration & API key
├── data/sample_applicants.json
├── agent/
│   ├── llm_client.py         # DeepSeek wrapper
│   ├── orchestrator.py       # Plan-Do-Observe loop
│   ├── decision_logger.py    # SQLite audit trail
│   └── tools/
│       ├── credit_scorer.py  # Risk scoring engine
│       └── rules_checker.py  # Hard rule enforcement
├── api/app.py                # FastAPI REST API
├── tests/
└── main.py                   # CLI entrypoint
```

## Setup
```bash
pip install -r requirements.txt
```

## Run CLI
```bash
python main.py
python main.py --id APP-001
```

## Run API
```bash
uvicorn api.app:app --reload
# API docs: http://localhost:8000/docs
# POST http://localhost:8000/underwrite
```

## Run Tests
```bash
pytest tests/ -v
```

## API Key
Set your DeepSeek API key in `config/settings.yaml` under `deepseek.api_key`.
