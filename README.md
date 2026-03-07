# Enterprise AI Agents Portfolio

A portfolio of **8 production-grade autonomous AI agents** that move beyond simple conversational bots, demonstrating complex reasoning, multi-step workflows, agent-to-agent communication, and autonomous decision-making using **DeepSeek** as the core LLM engine.

> **All 8 agents have been unified into a single platform** — see [`enterprise-ai-agents/`](enterprise-ai-agents/) for the current production version. The original standalone projects are preserved in their respective directories for reference.

---

## 🚀 The 8 AI Agents

| # | Agent | Domain | Core Capabilities |
|:---:|:---|:---|:---|
| **1** | **Credit Underwriting** | Lending | Logistic scoring, hard rule checks, APPROVE / REFER / REJECT with SQLite audit log |
| **2** | **Clinical Decision Support** | HealthTech | Multi-agent coordination (Cardiologist + Pharmacist), FHIR patient data, drug interaction detection |
| **3** | **Algo Trading (Crypto)** | FinTech | EMA/RSI signals, Kelly Criterion position sizing, circuit breakers, LLM trade rationale & daily journal |
| **4** | **AML / KYC Compliance** | RegTech | OCR/biometric simulation, OFAC/PEP sanctions screening, formal compliance reporting |
| **5** | **Insurance Underwriting** | Insurance | Unstructured document entity extraction, risk triage, auto-quote generation, broker email drafting |
| **6** | **Claims Processing** | Insurance | 7-step pipeline: workflow planning, weather verification, policy checks, fraud scoring, adjuster audit |
| **7** | **Procurement Negotiator** | Supply Chain | BATNA strategy, prompt-injection security guard, multi-round LLM supplier negotiation |
| **8** | **Pharmacy Management** | HealthTech | Demand forecasting, critical shortage alerts, natural language inventory queries, reorder justifications |

---

## 📁 Repository Structure

```
enterprise-ai-agents/      ← ✅ UNIFIED PLATFORM (start here)
algo-trading-agent/        ← original standalone project
aml-kyc-compliance-agent/
claims-processing-agent/
clinical-decision-support-agent/
credit-underwriting-agent/
insurance-underwriting-agent/
pharmacy-management-agent/
procurement-negotiator-agent/
```

---

## ⚡ Unified Platform — Quick Start

The `enterprise-ai-agents/` directory merges all 8 agents into one project with a shared config, shared LLM client, single FastAPI app, and interactive CLI.

### 1. Install dependencies
```powershell
cd "enterprise-ai-agents"
pip install -r requirements.txt
```

### 2. Configure your API key
Edit `enterprise-ai-agents/config/settings.yaml`:
```yaml
deepseek:
  api_key: "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
  base_url: "https://api.deepseek.com"
  model: "deepseek-chat"
```

### 3. Run any agent via CLI
```powershell
python main.py --agent trading
python main.py --agent kyc
python main.py --agent claims
python main.py --agent clinical
python main.py --agent credit
python main.py --agent insurance
python main.py --agent pharmacy
python main.py --agent procurement
```

Or launch the **interactive menu** (no flags needed):
```powershell
python main.py
```

### 4. Start the REST API
```powershell
uvicorn api.app:app --reload --port 8000
```
Interactive docs: `http://localhost:8000/docs`

### 5. Run the test suite
```powershell
python -m pytest tests/ -v
```
32 deterministic unit tests, no API key required.

---

## 🏗️ Architecture

All agents — standalone and unified — share the same production-ready principles:

- **Deterministic core, LLM reasoning layer** — math (DTI, RSI, Kelly fraction, fraud score) runs in Python; the LLM handles orchestration and natural language synthesis
- **Immutable audit logging** — every LLM call is appended to `logs/llm_audit.jsonl` (timestamp, prompt, response, latency); financial/compliance decisions additionally written to SQLite
- **Prompt-injection protection** — the Procurement agent actively screens inbound supplier messages for adversarial payloads
- **Fault-tolerant JSON parsing** — `parse_json()` strips LLM markdown code fences before parsing, with structured fallbacks on failure
- **FastAPI + OpenAPI** — every agent exposed as a documented REST endpoint at `/docs`
- **Offline-testable** — `pytest` suites use mock LLM responses; zero API calls required for CI

---

## 📊 Live API Test Results

All 8 agents verified against the live DeepSeek API:

| Agent | Result |
|---|---|
| Algo Trading | BUY @ $38,434 / SELL @ $37,857 · daily journal written |
| AML / KYC | Raj Sharma LOW/APPROVE · Viktor Petrov HIGH/OFAC match → REJECT |
| Claims Processing | Coverage ✓ · weather ✓ · fraud CLEAN · payout $290 · REVIEW |
| Clinical Decision | HIGH cardiac risk · URGENT · Warfarin–Metformin interaction flagged |
| Credit Underwriting | APP-001 REFER · APP-002 APPROVE · APP-003 REJECT |
| Insurance Underwriting | NovaTech LOW risk · $18,500 premium · $5M limit · broker email generated |
| Pharmacy Management | 2 critical shortages · 5 reorder-now items · NL query answered |
| Procurement Negotiator | $12.50 → $12.00 → $11.75/unit over 3 negotiation rounds |

---

## 🛠️ Running a Standalone Original Project

Each original directory is still runnable independently:

```powershell
cd "credit-underwriting-agent"
pip install -r requirements.txt
python main.py              # CLI demo
uvicorn api.app:app --reload  # API server
python -m pytest tests/ -v  # tests
```

---

*Powered by [DeepSeek](https://platform.deepseek.com) · Python · FastAPI · pandas · pytest*
