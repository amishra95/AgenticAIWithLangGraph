# main.py
# ─────────────────────────────────────────────────────────────────────────────
# Entry point — run with: python main.py --ticker NVDA
# ─────────────────────────────────────────────────────────────────────────────

import argparse
import os
from dotenv import load_dotenv
from graph import build_graph

# ANSI colors
BOLD  = "\033[1m"
GREEN = "\033[92m"
CYAN  = "\033[96m"
RED   = "\033[91m"
DIM   = "\033[2m"
RESET = "\033[0m"


def load_environment():
    """
    Load API keys from .env file and validate they're present.
    Exits with a clear error message if required keys are missing.
    """
    load_dotenv()  # reads .env into os.environ

    required_keys = {
        "OPENAI_API_KEY":    "OpenAI (or swap for ANTHROPIC_API_KEY)",
        "FINANCE_API_KEY":   "Yahoo Finance / AlphaVantage",
    }

    missing = []
    for key, label in required_keys.items():
        if not os.getenv(key):
            missing.append(f"  ✗ {key}  ({label})")

    if missing:
        print(f"\n{RED}{BOLD}Missing API keys in .env file:{RESET}")
        for m in missing:
            print(f"{RED}{m}{RESET}")
        print(f"\n{DIM}Copy .env.example → .env and fill in your keys.{RESET}\n")
        # NOTE: In M1 we warn but don't exit — no actual API calls yet.
        # In M2, change this to: raise SystemExit(1)
        print(f"{DIM}(Continuing anyway — M1 doesn't make live API calls yet){RESET}\n")


def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Finance Agent — LangGraph agentic pipeline",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --ticker NVDA
  python main.py --ticker AAPL
  python main.py --ticker TSLA
        """
    )
    parser.add_argument(
        "--ticker",
        type=str,
        required=True,
        help="Stock ticker symbol (e.g. NVDA, AAPL, TSLA)",
    )
    return parser.parse_args()


def main():
    # ── Banner ────────────────────────────────────────────────────────────────
    print(f"\n{BOLD}{CYAN}{'═' * 45}{RESET}")
    print(f"{BOLD}{CYAN}    FINANCE AGENT  |  Milestone 1 — Blueprint{RESET}")
    print(f"{BOLD}{CYAN}{'═' * 45}{RESET}")

    # ── Load environment ──────────────────────────────────────────────────────
    load_environment()

    # ── Parse CLI args ────────────────────────────────────────────────────────
    args = parse_args()
    ticker = args.ticker.strip().upper()
    print(f"  {DIM}Invoking graph with ticker: {BOLD}{ticker}{RESET}\n")

    # ── Build and compile the graph ───────────────────────────────────────────
    app = build_graph()

    # ── Define the initial state ──────────────────────────────────────────────
    # This is the starting AgentState passed into the graph's entry node.
    # Every field in AgentState must be initialized here (TypedDict requirement).
    initial_state = {
        "ticker":    ticker,
        "status":    "",
        "timestamp": "",
        "messages":  [],      # reducer will append to this
        "raw_data":  {},      # empty until M2 (API fetch node)
        "analysis":  {},      # empty until M3 (LLM analysis node)
        "error":     "",
    }

    # ── Invoke the graph ──────────────────────────────────────────────────────
    # app.invoke() runs the graph synchronously and returns the final state.
    # In M3+ use app.stream() to see state updates after each node in real time.
    final_state = app.invoke(initial_state)

    # ── Print final state summary ─────────────────────────────────────────────
    print(f"{BOLD}{GREEN}{'─' * 45}{RESET}")
    print(f"{BOLD}{GREEN}  FINAL STATE SUMMARY{RESET}")
    print(f"{BOLD}{GREEN}{'─' * 45}{RESET}")
    print(f"  Ticker    : {BOLD}{final_state.get('ticker')}{RESET}")
    print(f"  Status    : {final_state.get('status')}")
    print(f"  Timestamp : {final_state.get('timestamp')}")
    print(f"\n  Full message log:")
    for msg in final_state.get("messages", []):
        print(f"    {DIM}• {msg}{RESET}")

    if final_state.get("error"):
        print(f"\n  {RED}Error: {final_state['error']}{RESET}")

    print(f"\n{BOLD}{GREEN}  ✅  Graph ran successfully — Milestone 1 complete!{RESET}")
    print(f"{BOLD}{GREEN}{'═' * 45}{RESET}\n")


if __name__ == "__main__":
    main()
