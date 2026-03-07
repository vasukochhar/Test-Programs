# Enterprise AI Agents — Unified Platform

A unified platform of **8 production-grade autonomous AI agents** built with Python and [DeepSeek LLM](https://platform.deepseek.com). Each agent solves a distinct enterprise domain — from financial risk to clinical decisions — all running from a single codebase with a shared configuration, shared LLM client, REST API, and interactive CLI.

---

## Agents

| # | Agent | Domain | Key Capability |
|---|---|---|---|
| 1 | **Algo Trading** | FinTech | EMA/RSI signals, Kelly-sized positions, daily journal |
| 2 | **AML / KYC Compliance** | RegTech | Identity OCR, biometric liveness, OFAC sanctions screening |
| 3 | **Claims Processing** | Insurance | Coverage check, weather verification, fraud detection, payout calculation |
| 4 | **Clinical Decision Support** | HealthTech | Cardiology risk, drug-drug interactions, FHIR patient data |
| 5 | **Credit Underwriting** | Lending | DTI/LTV scoring, APPROVE / REFER / REJECT with SQLite audit log |
| 6 | **Insurance Underwriting** | Insurance | Entity extraction, risk triage, auto-quote, broker email generation |
| 7 | **Pharmacy Management** | HealthTech | Inventory demand forecasting, critical shortage alerts, NL query |
| 8 | **Procurement Negotiator** | Supply Chain | BATNA strategy, multi-round LLM negotiation, prompt-injection guard |

---

## Project Structure

```
enterprise-ai-agents/
├── main.py                        # Interactive CLI + --agent flag
├── requirements.txt
├── config/
│   └── settings.yaml              # Unified config for all 8 agents
├── agents/
│   ├── shared/
│   │   ├── config.py              # Central config loader
│   │   └── llm_client.py          # chat() + parse_json() shared utilities
│   ├── algo_trading/
│   ├── aml_kyc/
│   ├── claims_processing/
│   ├── clinical_decision/
│   │   └── sub_agents/            # Cardiology + Pharmacist sub-agents
│   ├── credit_underwriting/
│   ├── insurance_underwriting/
│   ├── pharmacy/
│   └── procurement/
├── api/
│   └── app.py                     # Unified FastAPI application
├── data/                          # Sample inputs for all agents
├── logs/                          # LLM audit log (JSONL) + SQLite decision DBs
└── tests/                         # 32 deterministic unit tests
```

---

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure your API key

Edit `config/settings.yaml` and set your DeepSeek API key:

```yaml
deepseek:
  api_key: "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
  base_url: "https://api.deepseek.com"
  model: "deepseek-chat"
```

### 3. Run an agent (CLI)

```bash
# Interactive menu
python main.py

# Run a specific agent directly
python main.py --agent trading
python main.py --agent kyc
python main.py --agent claims
python main.py --agent clinical
python main.py --agent credit
python main.py --agent insurance
python main.py --agent pharmacy
python main.py --agent procurement
```

### 4. Run all agents in sequence

```bash
python main.py --agent all
```

### 5. Start the REST API

```bash
uvicorn api.app:app --reload --port 8000
```

Interactive API docs: `http://localhost:8000/docs`

---

## REST API Endpoints

| Method | Endpoint | Agent |
|---|---|---|
| `POST` | `/trading/run-session` | Algo Trading |
| `POST` | `/kyc/verify-identity` | AML / KYC |
| `POST` | `/claims/submit-claim` | Claims Processing |
| `POST` | `/clinical/assess` | Clinical Decision Support |
| `POST` | `/credit/underwrite` | Credit Underwriting |
| `POST` | `/insurance/submit` | Insurance Underwriting |
| `GET` | `/pharmacy/inventory-assessment` | Pharmacy Management |
| `POST` | `/procurement/start-negotiation` | Procurement Negotiator |
| `GET` | `/health` | System health check |

---

## Running Tests

```bash
python -m pytest tests/ -v
```

32 deterministic unit tests covering all agents. No API key required — tests use mock LLM responses.

```
32 passed in ~11s
```

---

## Architecture

### Shared Utilities (`agents/shared/`)

- **`config.py`** — Loads `config/settings.yaml` once; exposes `settings`, `PROJECT_ROOT`, `DATA_DIR`, `LOGS_DIR`.
- **`llm_client.py`** — Wraps the DeepSeek API via the OpenAI-compatible SDK. Provides:
  - `chat(system, user) -> str` — single LLM call with structured audit logging to `logs/llm_audit.jsonl`
  - `parse_json(raw) -> dict | None` — strips markdown code fences (` ```json ... ``` `) then parses JSON, returning `None` on failure instead of raising

### Agent Pattern

Every agent follows the same pattern:

```
Input data  →  orchestrator.run()  →  LLM calls via chat()  →  Structured output dict
```

Sub-agents (e.g. clinical cardiology + pharmacist) feed into a synthesis step, all coordinated by the orchestrator.

### Audit Logging

- All LLM calls are appended to `logs/llm_audit.jsonl` (timestamp, model, system prompt, user prompt, raw response, latency)
- Credit underwriting and AML/KYC decisions are also written to SQLite databases in `logs/`

---

## Configuration Reference (`config/settings.yaml`)

| Section | Agent | Key Fields |
|---|---|---|
| `deepseek` | All | `api_key`, `base_url`, `model` |
| `trading` | Algo Trading | `pair`, `paper_mode`, `initial_capital` |
| `strategy` | Algo Trading | `ema_fast`, `ema_slow`, `rsi_period` |
| `risk` | Algo Trading | `daily_loss_limit_percent`, `kelly_win_rate` |
| `underwriting` | Credit | `max_dti`, `min_credit_score`, `auto_approve_threshold` |
| `kyc` | AML/KYC | `face_match_threshold`, `low_risk_max_score`, `high_risk_min_score` |
| `claims` | Claims | `fraud_score_threshold`, `auto_process_max_amount` |
| `fhir` | Clinical | `use_mock`, `base_url` |
| `clinical` | Clinical | `cardiac_risk_age_threshold`, `high_glucose_mmol` |
| `insurance_underwriting` | Insurance | `auto_decline_threshold`, `referral_triggers` |
| `pharmacy` | Pharmacy | `critical_days_threshold`, `reorder_days_threshold` |
| `negotiation` | Procurement | `max_rounds`, `concession_rate` |

---

## Sample Data (`data/`)

| File | Used By |
|---|---|
| `sample_applicants.json` | Credit Underwriting |
| `sanctions_list.json` | AML / KYC |
| `sample_claim.json` | Claims Processing |
| `weather_events.json` | Claims Processing |
| `mock_fhir_patient.json` | Clinical Decision Support |
| `sample_submission.txt` | Insurance Underwriting |
| `sku_catalog.csv` | Pharmacy Management |

---

## Tech Stack

| Layer | Technology |
|---|---|
| LLM | DeepSeek `deepseek-chat` (OpenAI-compatible API) |
| API | FastAPI + Uvicorn |
| Data | pandas, numpy |
| Config | PyYAML |
| Persistence | SQLite (via stdlib `sqlite3`) |
| Testing | pytest |
| Runtime | Python 3.10+ |

---

## Live API Test Results

All agents verified against the live DeepSeek API:

| Agent | Result |
|---|---|
| Algo Trading | BUY @ $38,434 / SELL @ $37,857, daily journal written |
| AML / KYC | Raj Sharma LOW/APPROVE; Viktor Petrov HIGH/OFAC match → REJECT |
| Claims Processing | Coverage ✓, weather ✓, fraud CLEAN, payout $290, REVIEW |
| Clinical Decision | HIGH cardiac risk, URGENT, Warfarin–Metformin interaction flagged |
| Credit Underwriting | APP-001 REFER, APP-002 APPROVE, APP-003 REJECT |
| Insurance Underwriting | NovaTech LOW risk, $18,500 premium quoted, broker email generated |
| Pharmacy Management | 2 critical shortages, 5 reorder-now items, NL query answered |
| Procurement Negotiator | $12.50 → $12.00 → $11.75/unit over 3 negotiation rounds |

---

## License

MIT
