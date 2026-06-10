# Audit Intelligence Platform

AI-Powered Multi-Agent Audit Analytics System built using BeeAI Framework, FastAPI, Supabase, and Gemini.

---

# Overview

Audit Intelligence Platform is a production-oriented multi-agent system designed to answer audit-related business questions using specialized AI agents.

The platform combines:

* BeeAI Framework
* FastAPI Microservices
* Supabase PostgreSQL
* Gemini LLM
* Python Sandbox Execution
* Dynamic Chart Generation
* Multi-Agent Coordination

The system follows an Agent-to-Agent (A2A) architecture where each agent is deployed as an independent service and coordinated through a BeeAI Coordinator Agent.

---

# Architecture

![Audit Intelligence Platform Architecture](docs/architecture.png)

---

# Agent Responsibilities

## SQL Agent

Port: 8001

Purpose:

* Natural Language to SQL
* Database querying
* Audit retrieval
* Findings retrieval
* Corrective action retrieval

Examples:

* How many audits are completed?
* Show audits in Finance department.
* Count high severity findings.

---

## KPI Agent

Port: 8002

Purpose:

* Business metrics
* Audit KPIs
* Completion rates
* Department performance
* Risk indicators

Examples:

* Audit completion percentage
* Open findings ratio
* Average corrective action duration

---

## Code Agent

Port: 8003

Purpose:

* Dynamic visualization generation
* Chart creation
* Graph analytics
* Python code generation

Examples:

* Create audit completion chart.
* Plot findings by department.
* Generate audit trend graph.

---

## Sandbox Service

Port: 8004

Purpose:

* Safe Python execution
* Graph rendering
* Output generation

Responsibilities:

* Execute generated code
* Store chart files
* Return execution results

---

## Report Agent

Port: 8005

Purpose:

* Executive summaries
* Business insights
* Final reporting
* Human-friendly explanations

Examples:

* Summarize audit performance.
* Create executive report.
* Explain KPI results.

---

## Coordinator Agent

Port: 8000

Purpose:

* Query routing
* Agent selection
* Multi-agent orchestration

Responsibilities:

* Understand user intent
* Select appropriate agent
* Return final response

Built using:

* BeeAI RequirementAgent

---

# Technology Stack

## AI Layer

* BeeAI Framework
* Google gemini-flash-lite-latest

## Backend

* FastAPI
* Uvicorn

## Database

* Supabase PostgreSQL

## Data Analysis

* Pandas
* NumPy

## Visualization

* Matplotlib

## HTTP Communication

* Requests

---

# Project Structure

```text
audit-ai/

├── cli/
│   └── app.py

├── database/
│   ├── schema.sql
│   ├── generate_data.py
│   ├── seed_data.py
│   └── supabase_client.py

├── data/
│   ├── audits.csv
│   ├── auditors.csv
│   ├── findings.csv
│   ├── departments.csv
│   └── corrective_actions.csv

├── services/
│
│   ├── coordinator-service/
│   │
│   ├── sql-agent-service/
│   │
│   ├── kpi-agent-service/
│   │
│   ├── code-agent-service/
│   │
│   ├── sandbox-service/
│   │
│   └── report-agent-service/

└── README.md
```

---

# Database Schema

Main Tables:

## audits

Stores audit information.

Fields:

* id
* audit_name
* department
* status
* audit_date
* auditor_id

---

## auditors

Stores auditor information.

Fields:

* id
* name
* designation

---

## findings

Stores audit findings.

Fields:

* id
* audit_id
* severity
* description
* status

---

## corrective_actions

Stores corrective actions.

Fields:

* id
* finding_id
* owner
* due_date
* status

---

# Dummy Dataset

Generated Records:

| Table              | Records |
| ------------------ | ------- |
| audits             | 1000    |
| findings           | 3000    |
| corrective_actions | 3000    |
| auditors           | 100     |
| departments        | 10      |

---

# Installation

Create virtual environment:

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create .env file:

```env
GEMINI_API_KEY=YOUR_API_KEY

DB_HOST=YOUR_HOST
DB_PORT=5432
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=password
```

---

# Running Services

## SQL Agent

```bash
cd services/sql-agent-service

uvicorn main:app --reload --port 8001
```

---

## KPI Agent

```bash
cd services/kpi-agent-service

uvicorn main:app --reload --port 8002
```

---

## Code Agent

```bash
cd services/code-agent-service

uvicorn main:app --reload --port 8003
```

---

## Sandbox Service

```bash
cd services/sandbox-service

uvicorn main:app --reload --port 8004
```

---

## Report Agent

```bash
cd services/report-agent-service

uvicorn main:app --reload --port 8005
```

---

## Coordinator Agent

```bash
cd services/coordinator-service

uvicorn main:app --reload --port 8000
```
---

## Audit AI CLI

![Audit Intelligence Platform Architecture](docs/audi-ai-cli.png)

```bash
cd cli/

python app.py
```
---

# Example Requests

## SQL Query

```json
{
  "question": "How many audits are completed?"
}
```

---

## KPI Query

```json
{
  "question": "What is the audit completion rate?"
}
```

---

## Visualization Query

```json
{
  "question": "Generate a chart of audits by department"
}
```

---

## Report Query

```json
{
  "question": "Create an executive summary of audit performance"
}
```

---

# API Ports

| Service      | Port |
| ------------ | ---- |
| Coordinator  | 8000 |
| SQL Agent    | 8001 |
| KPI Agent    | 8002 |
| Code Agent   | 8003 |
| Sandbox      | 8004 |
| Report Agent | 8005 |

---

# Current Capabilities

* Natural Language to SQL
* Dynamic KPI Calculation
* Audit Analytics
* Dynamic Chart Generation
* Secure Python Execution
* Executive Report Generation
* BeeAI Agent Routing
* Supabase Integration

---

# Author

Deepan

Audit Intelligence Platform

Built using BeeAI Framework, FastAPI, Supabase, and Gemini.
