# Enterprise AI Agents Portfolio

Welcome to the Enterprise AI Agents Portfolio. This repository contains a collection of **8 independent, production-grade autonomous AI agents**. These agents move beyond simple conversational bots, demonstrating complex reasoning, multi-step workflows, agent-to-agent communication, and autonomous decision-making using **DeepSeek** as the core Large Language Model (LLM) engine.

All projects share a unified, LLM-first architecture designed for scaling in high-stakes, regulated enterprise environments.

## 🚀 The 8 AI Agents

| # | Agent Name | Directory | Core Capabilities |
|:---:|:---|:---|:---|
| **1** | **Credit Underwriting Agent** | `credit-underwriting-agent/` | Logistic scoring, SHAP-style logic, hard rule checking, and LLM-driven decision narratives. |
| **2** | **Clinical Decision Support Agent** | `clinical-decision-support-agent/` | Multi-agent coordination (Cardiologist, Pharmacist) synthesizing clinical recommendations from FHIR-like mock data. |
| **3** | **Algo Trading Agent (Crypto)** | `algo-trading-agent/` | EMA/RSI technical indicators, Kelly Criterion position sizing, circuit breakers, and LLM trade rationales. |
| **4** | **AML/KYC Compliance Agent** | `aml-kyc-compliance-agent/` | OCR/Biometric ingestion simulation, Sanctions/PEP watchlist screening, and formal compliance reporting. |
| **5** | **Insurance Underwriting Agent** | `insurance-underwriting-agent/` | Unstructured document entity extraction, risk triage, quote generation, and broker email drafting. |
| **6** | **Claims Processing Agent** | `claims-processing-agent/` | 7-agent pipeline: workflow planning, weather verification, policy checks, fraud assessment, and adjuster audit summaries. |
| **7** | **Procurement Negotiator Agent** | `procurement-negotiator-agent/` | Private BATNA strategy calculation, prompt injection security guarding, and multi-round supplier negotiation dialogue. |
| **8** | **Pharmacy Management Agent** | `pharmacy-management-agent/` | Inventory demand forecasting, natural language querying of stock, and DSCSA-compliant replenishment justifications. |

---

## 🏗️ Core Architecture Framework

Every agent in this repository operates on a strict, production-ready framework:

- **Isolated Dependency Management**: Each project is entirely self-contained with its own `requirements.txt` and package dependencies.
- **RESTful API Native**: Every agent exposes its core functions via a **FastAPI** backend, fully documented automatically via OpenAPI/Swagger (`/docs`).
- **Separation of Concerns**: Architecture split into strict modules (`config`, `data`, `agent/tools`, `api`). 
- **Immutable Audit Logging**: All LLM inputs, outputs, system prompts, and final decisions are logged (via JSONL or SQLite) for full traceability and compliance.
- **Deterministic Safeguards**: Mathematical calculations (e.g., DTI, Kelly fraction, RSI) and hard business rules are run in standard Python; the LLM handles reasoning, orchestration, and natural language synthesis.
- **Unit Testing**: robust `pytest` suites verifying all deterministic logic offline without invoking the API.

---

## 🛠️ How to Run Any Agent

Since all 8 projects follow the same architectural pattern, you can run any of them using the same three steps.

### 1. Install Dependencies
Navigate into the specific project directory and install the requirements:
```powershell
cd "d:\test programs\<project-name>"
pip install -r requirements.txt
```

### 2. Run the Command-Line Interface (CLI) Demo
This will run the agent against local mock data and print the output to the console:
```powershell
python main.py
```

### 3. Run the API Server
Start the local FastAPI server to expose endpoints:
```powershell
uvicorn api.app:app --reload
```
You can then hit the endpoints directly (e.g., `http://localhost:8000/health` or `http://localhost:8000/docs` to view the interactive API playground).

### 4. Run the Test Suite
Ensure the deterministic logic works without making live API calls:
```powershell
python -m pytest tests/ -v
```

---
*Note: These projects rely on the DeepSeek API. The API key and exact model settings are configured globally inside each project's `config/settings.yaml` file.*
