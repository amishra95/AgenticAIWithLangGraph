# graph.py
# ─────────────────────────────────────────────────────────────────────────────
# Graph Assembly — where you wire nodes together into a compiled pipeline.
#
# LangGraph concepts used here:
#   StateGraph   : the graph builder. Takes your AgentState as its schema.
#   add_node     : registers a node (name → function)
#   add_edge     : adds a FIXED edge (always goes A → B)
#   set_entry_point : which node runs first
#   set_finish_point: which node is the terminal node
#   compile()    : locks the graph. After this it's immutable and runnable.
#
# In M2+ you'll use add_conditional_edges() to branch based on state values
# (e.g., route to error_node if state["error"] is set).
# ─────────────────────────────────────────────────────────────────────────────

from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from state import AgentState
from nodes import ticker_intake_node, ticker_print_node

from tools import get_stock_price, get_recent_news
from langgraph.prebuilt import ToolNode, tools_condition


def build_graph():
    tools = [get_stock_price, get_recent_news]
    tool_node = ToolNode(tools)
    llm = ChatOpenAI(model="gpt-4o")
    llm_with_tools = llm.bind_tools(tools)

    """
    
    Assemble and compile the Milestone 1 graph.

    Graph topology:
        [START]
           ↓
        Node A  (ticker_intake_node)
           ↓  ← fixed edge, always proceeds
        Node B  (ticker_print_node)
           ↓
        [END]

    Returns a compiled LangGraph app ready to invoke.
    """

    # ── 1. Initialize the graph with your state schema ────────────────────────
    # StateGraph is generic — you pass your TypedDict so LangGraph knows
    # the shape of the state object flowing between nodes.
    builder = StateGraph(AgentState)

    # ── 2. Register nodes ─────────────────────────────────────────────────────
    # add_node(name, function)
    # The name is used when adding edges — it's just a string identifier.
    builder.add_node("ticker_intake", ticker_intake_node)

    builder.add_node("tools", tool_node) 
    builder.add_node("llm", llm_with_tools)
    builder.add_edge("ticker_intake", "llm")
    builder.add_edge("tools", "llm")

    builder.add_conditional_edges(
        "llm",
        tools_condition,
        {
            "tools": "tools",
            END: END
        }
    )



    # ── 3. Set the entry point ────────────────────────────────────────────────
    # This tells LangGraph which node receives the initial invocation.
    builder.set_entry_point("ticker_intake")

    # ── 4. Add edges ──────────────────────────────────────────────────────────
    # Fixed edge: ticker_intake → ticker_print (always, no conditions)
    #
    # M2 upgrade: replace this with add_conditional_edges() to branch:
    #   builder.add_conditional_edges(
    #       "ticker_intake",
    #       route_after_intake,        ← a function that reads state and returns a node name
    #       {"fetch": "fetch_data", "error": "error_handler"}
    #   )

    # ── 5. Set the finish point ───────────────────────────────────────────────
    # END is a LangGraph sentinel — graph halts here.

    # ── 6. Compile ────────────────────────────────────────────────────────────
    # compile() validates the graph (checks for unreachable nodes, missing edges)
    # and returns a runnable app object.
    app = builder.compile()

    return app
