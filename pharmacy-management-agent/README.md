# Pharmacy Management Agent

LLM-powered predictive replenishment and inventory management system using DeepSeek. Provides demand forecasting, reorder alerts, NL queries, and DSCSA-compliant justifications.

## Setup & Run
```bash
pip install -r requirements.txt
python main.py
uvicorn api.app:app --reload
# GET http://localhost:8000/inventory-assessment
# POST http://localhost:8000/query  {"question": "What is Metformin stock status?"}
# GET http://localhost:8000/replenishment-justification/SKU-0204
pytest tests/ -v
```
