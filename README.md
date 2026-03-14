# Finance Agent — Milestone 1: The Blueprint

## Project Structure
```
finance_agent/
├── main.py          ← Entry point: run with --ticker NVDA
├── state.py         ← AgentState definition (shared memory object)
├── nodes.py         ← Node A (ticker intake) + Node B (printer/receiver)
├── graph.py         ← Graph assembly & compilation
├── .env.example     ← Template for your API keys
└── requirements.txt ← All dependencies
```

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Add your API keys
```bash
cp .env.example .env
# Then edit .env with your real keys
```

### 3. Run
```bash
python main.py --ticker NVDA
python main.py --ticker AAPL
python main.py --ticker TSLA
```

## What Milestone 1 Does

```
[CLI --ticker NVDA]
        ↓
  ┌─────────────┐
  │   Node A    │  ← ticker_intake_node
  │  "Intake"   │    Validates ticker, stamps timestamp,
  │             │    writes to AgentState
  └──────┬──────┘
         │  AgentState flows through
         ↓
  ┌─────────────┐
  │   Node B    │  ← ticker_print_node
  │  "Printer"  │    Reads from AgentState, pretty-prints
  │             │    confirms data flow worked
  └─────────────┘
        ↓
   ✅ SUCCESS
```

## AgentState Fields (your global memory object)
| Field | Type | Description |
|-------|------|-------------|
| `ticker` | str | Stock symbol e.g. "NVDA" |
| `status` | str | Pipeline stage tracker |
| `messages` | list | Conversation / log history |
| `raw_data` | dict | Raw API response (Milestone 2+) |
| `analysis` | dict | LLM analysis output (Milestone 3+) |
| `error` | str | Error message if something fails |
| `timestamp` | str | When the run started |

## Milestone Roadmap
- **M1 ✅** Stateless graph — ticker flows A → B
- **M2** Add Yahoo Finance tool node — fetch real stock data
- **M3** Add LLM analysis node — GPT/Claude reads the data
- **M4** Add memory + multi-step reasoning loops
