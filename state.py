# state.py
# ─────────────────────────────────────────────────────────────────────────────
# AgentState — the shared memory object every node reads from and writes to.
#
# Think of this like a Java global state object passed by reference through
# every function in the pipeline. LangGraph ensures immutable updates:
# each node returns a *partial* dict and LangGraph merges it in.
# ─────────────────────────────────────────────────────────────────────────────

from typing import TypedDict, Annotated
import operator


class AgentState(TypedDict):
    """
    The single source of truth flowing through the entire graph.

    LangGraph passes this between every node. Each node receives the full
    state and returns only the fields it wants to update.

    Fields marked with Annotated[list, operator.add] use a "reducer":
    instead of overwriting the list, new items are APPENDED. This is how
    LangGraph handles shared mutable lists safely.
    """

    # ── Core input ────────────────────────────────────────────────────────────
    ticker: str
    # The stock symbol entered by the user. e.g. "NVDA", "AAPL", "TSLA"

    # ── Pipeline tracking ─────────────────────────────────────────────────────
    status: str
    # Tracks which stage the pipeline is at.
    # Values: "initialized" → "data_fetched" → "analyzed" → "complete" | "error"

    timestamp: str
    # ISO timestamp of when this run started. Set once in Node A.

    # ── Message log (uses reducer — items are appended, never overwritten) ────
    messages: Annotated[list[str], operator.add]
    # A running log of what each node did. Great for debugging.
    # Because of the reducer, each node just returns: {"messages": ["my log"]}
    # and LangGraph appends it — no need to re-pass the full list.

    # ── Data fields (populated in Milestone 2+) ───────────────────────────────
    raw_data: dict
    # Raw JSON response from Yahoo Finance / AlphaVantage API.
    # Empty dict in Milestone 1 — filled in M2 when we add the fetch node.

    analysis: dict
    # LLM-generated analysis of the stock.
    # Empty dict in Milestone 1 — filled in M3 when we add the LLM node.

    # ── Error handling ────────────────────────────────────────────────────────
    error: str
    # If any node fails, it writes the error message here.
    # Conditional edges in M2+ will route to an error handler node if set.
