# BidFlow AI 🤖📊

> An intelligent bid management agent that reads your emails, stores opportunities, generates presentations, and answers your questions — all autonomously.

Built as a demonstration of **AI agents with MCP tool calling**, connecting a local LLM to real external tools: a live Postgres database and a PowerPoint generator.

---

## What it does

Paste a bid email in. The agent does the rest.

```
📧 Incoming bid email
        ↓
🧠 Agent extracts: name, client, value, deadline, summary
        ↓
🗄️  Saves to Postgres database
        ↓
📊 Generates a .pptx presentation brief on your desktop
        ↓
💬 Chatbot lets you query all opportunities in plain English
```

---

## Demo

```bash
$ python test.py

[Calling tool: save_to_db with {'client': 'NEOM', 'value': 2000000, ...}]
[Tool result: {'status': 'saved', 'id': 5}]

[Calling tool: create_presentation with {'name': 'RFP - Smart City Sensors', ...}]
[Tool result: {'status': 'created', 'path': 'C:\Users\...\Desktop\RFP_-_Smart_City_Sensors_brief.pptx'}]

Agent: The bid has been saved and a presentation brief has been created on your desktop.
```

```bash
$ python chatbot.py

Bid Chatbot — type 'exit' to quit

You: show me all opportunities
Agent: Current bid opportunities:
  • IT Infrastructure Upgrade — Saudi Aramco — $500,000    — due Jun 1 2026
  • RFP - Smart City Sensors  — NEOM         — $2,000,000  — due Jul 15 2026

You: what is the total value of all bids?
Agent: The total value across all opportunities is $2,500,000.
```

---

## Project structure

```
bidflow-ai/
├── agent.py           # Core agent loop with MCP tool calling
├── chatbot.py         # Natural language chatbot interface
├── db.py              # Postgres connection and queries
├── tools.py           # MCP tool schemas (what the agent can call)
├── presentation.py    # .pptx generator (python-pptx)
├── test.py            # End-to-end test script
├── .env.example       # Environment variable template
└── README.md
```

---

## Tech stack

| Layer | Technology |
|---|---|
| LLM | Llama 3.1 via Ollama (local, free, no rate limits) |
| Agent framework | OpenAI-compatible API |
| Tool calling | MCP (Model Context Protocol) |
| Database | PostgreSQL |
| Presentations | python-pptx |
| Config | python-dotenv |

---

## Getting started

### Prerequisites
- Python 3.10+
- PostgreSQL running locally
- [Ollama](https://ollama.com/download) installed

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/bidflow-ai.git
cd bidflow-ai
```

### 2. Install dependencies
```bash
pip install psycopg2-binary python-dotenv python-pptx openai
```

### 3. Pull the model
```bash
ollama pull llama3.1
```

### 4. Set up the database
Run this in your Postgres client:
```sql
CREATE TABLE IF NOT EXISTS opportunities (
    id           SERIAL PRIMARY KEY,
    name         VARCHAR(255) NOT NULL,
    client       VARCHAR(255),
    deadline     DATE,
    value        NUMERIC(15, 2),
    source_email TEXT,
    summary      TEXT,
    created_at   TIMESTAMPTZ DEFAULT NOW()
);
```

### 5. Configure environment
```bash
cp .env.example .env
```
Fill in your `.env`:
```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=yourpassword
MY_EMAIL=you@yourcompany.com
```

### 6. Run it
```bash
# Process a bid email and generate a presentation
python test.py

# Launch the chatbot
python chatbot.py
```

---

## How MCP tool calling works

The agent doesn't follow hardcoded logic — it **reasons** about which tools to call based on the user's request. Three tools are registered:

| Tool | What it does |
|---|---|
| `save_to_db` | Extracts structured fields from raw email text and inserts into Postgres |
| `create_presentation` | Builds a 4-slide `.pptx` brief and saves to desktop |
| `query_database` | Runs a SELECT query and returns results for the chatbot to reason over |

The agent sees the tool schemas, reads the email, decides `save_to_db` → `create_presentation` is the right sequence, executes both, and returns a natural language confirmation. No if/else. Pure reasoning.

---

## Acknowledgements

Built as an internship project to learn AI agent development with MCP. Inspired by real-world bid management workflows.