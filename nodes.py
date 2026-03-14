# nodes.py
# ─────────────────────────────────────────────────────────────────────────────
# Graph Nodes — each node is a plain Python function.
#
# LangGraph contract:
#   - Input:  the full AgentState dict
#   - Output: a PARTIAL dict with only the fields you're updating
#             (LangGraph merges this back into the state automatically)
#
# Milestone 1 has two nodes:
#   Node A — ticker_intake_node  : validates input, stamps time, logs entry
#   Node B — ticker_print_node   : reads state, pretty-prints it, confirms flow
# ─────────────────────────────────────────────────────────────────────────────

from datetime import datetime, timezone
from state import AgentState


# ── ANSI color codes for terminal output ──────────────────────────────────────
CYAN   = "\033[96m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
BOLD   = "\033[1m"
RESET  = "\033[0m"
DIM    = "\033[2m"


# ─────────────────────────────────────────────────────────────────────────────
# NODE A — Ticker Intake
# Responsibility: Accept the raw ticker string, validate it, stamp the run.
# In M2 this is where we'll trigger the API fetch.
# ─────────────────────────────────────────────────────────────────────────────

def ticker_intake_node(state: AgentState) -> dict:
    """
    Node A: Entry point of the graph.

    Receives the ticker from AgentState (set by main.py before graph invocation),
    normalizes it to uppercase, does basic validation, and stamps the timestamp.

    Returns a partial state update — only the fields this node is responsible for.
    """
    print(f"\n{BOLD}{CYAN}┌─────────────────────────────────┐{RESET}")
    print(f"{BOLD}{CYAN}│        NODE A — INTAKE          │{RESET}")
    print(f"{BOLD}{CYAN}└─────────────────────────────────┘{RESET}")

    ticker = state.get("ticker", "").strip().upper()

    # Basic validation — tickers are 1-5 uppercase letters
    if not ticker:
        print(f"  {RED}✗ No ticker provided{RESET}")
        return {
            "status": "error",
            "error": "No ticker symbol provided.",
            "messages": ["[Node A] ERROR: No ticker provided."],
        }

    if not ticker.isalpha() or len(ticker) > 5:
        print(f"  {RED}✗ Invalid ticker format: '{ticker}'{RESET}")
        return {
            "status": "error",
            "error": f"Invalid ticker format: '{ticker}'. Must be 1-5 letters.",
            "messages": [f"[Node A] ERROR: Invalid ticker '{ticker}'."],
        }

    # Stamp the run time (UTC)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    print(f"  {GREEN}✓ Ticker received   : {BOLD}{ticker}{RESET}")
    print(f"  {GREEN}✓ Timestamp         : {now}{RESET}")
    print(f"  {GREEN}✓ Status            : initialized{RESET}")
    print(f"  {DIM}  → Passing state to Node B...{RESET}\n")

    # Return ONLY the fields we're updating.
    # LangGraph merges this with the existing state.
    return {
        "ticker":    ticker,
        "timestamp": now,
        "status":    "initialized",
        "error":     "",
        "messages":  [f"[Node A] Ticker '{ticker}' received and validated at {now}."],
    }


# ─────────────────────────────────────────────────────────────────────────────
# NODE B — Ticker Printer / Receiver
# Responsibility: Read final state, confirm data flowed correctly, print it.
# In M2 this becomes the "fetch" node that calls Yahoo Finance.
# ─────────────────────────────────────────────────────────────────────────────

def ticker_print_node(state: AgentState) -> dict:
    """
    Node B: Terminal node for Milestone 1.

    Reads the AgentState (already updated by Node A) and prints a confirmation
    that data flowed through the graph successfully.

    This node will be replaced/extended in M2 with real API calls.
    """
    print(f"{BOLD}{YELLOW}┌─────────────────────────────────┐{RESET}")
    print(f"{BOLD}{YELLOW}│       NODE B — RECEIVER         │{RESET}")
    print(f"{BOLD}{YELLOW}└─────────────────────────────────┘{RESET}")

    ticker    = state.get("ticker", "N/A")
    timestamp = state.get("timestamp", "N/A")
    status    = state.get("status", "N/A")
    log       = state.get("messages", [])

    print(f"  {YELLOW}📨 State received from Node A:{RESET}")
    print(f"     Ticker    : {BOLD}{ticker}{RESET}")
    print(f"     Timestamp : {timestamp}")
    print(f"     Status    : {status}")
    print(f"\n  {YELLOW}📋 Message log so far:{RESET}")
    for entry in log:
        print(f"     {DIM}{entry}{RESET}")

    print(f"\n  {GREEN}✓ Data flow confirmed — graph executed successfully!{RESET}\n")

    # Update status to "complete" and add our own log entry
    return {
        "status":   "complete",
        "messages": [f"[Node B] State received. Ticker='{ticker}'. Pipeline complete."],
    }
