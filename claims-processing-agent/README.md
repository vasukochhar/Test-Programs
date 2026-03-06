# Claims Processing Agent

LLM-powered multi-agent (7 agents) autonomous claims processor using DeepSeek. Handles low-complexity catastrophe claims with human-in-the-loop final approval.

## Setup & Run
```bash
pip install -r requirements.txt
python main.py
uvicorn api.app:app --reload  # GET http://localhost:8000/submit-claim/demo
pytest tests/ -v
```
