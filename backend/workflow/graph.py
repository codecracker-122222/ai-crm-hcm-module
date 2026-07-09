from langgraph.graph import StateGraph, END

from workflow.state import HCPState
from workflow.tools import (
    log_interaction,
    edit_interaction,
    search_hcp,
    summarize_interaction,
    suggest_followup
)


def router(state: HCPState):
    message = state["user_input"].lower()

    if "edit" in message:
        return "edit"

    elif "search" in message:
        return "search"

    elif "summary" in message:
        return "summary"

    elif "follow" in message:
        return "followup"

    else:
        return "log"


def log_node(state: HCPState):
    result = log_interaction.invoke({
        "hcp_name": state["hcp_name"],
        "interaction_type": state["interaction_type"],
        "topics": state["topics"],
        "sentiment": state["sentiment"],
        "follow_up": state["follow_up"]
    })

    state["response"] = result
    return state


def edit_node(state: HCPState):
    result = edit_interaction.invoke({
        "interaction_id": 1,
        "follow_up": state["follow_up"]
    })

    state["response"] = result
    return state


def search_node(state: HCPState):
    result = search_hcp.invoke({
        "hcp_name": state["hcp_name"]
    })

    state["response"] = str(result)
    return state


def summary_node(state: HCPState):
    result = summarize_interaction.invoke({
        "text": state["topics"]
    })

    state["response"] = result
    return state


def followup_node(state: HCPState):
    result = suggest_followup.invoke({
        "topic": state["topics"]
    })

    state["response"] = result
    return state


workflow = StateGraph(HCPState)

workflow.add_node("log", log_node)
workflow.add_node("edit", edit_node)
workflow.add_node("search", search_node)
workflow.add_node("summary", summary_node)
workflow.add_node("followup", followup_node)

workflow.set_conditional_entry_point(
    router,
    {
        "log": "log",
        "edit": "edit",
        "search": "search",
        "summary": "summary",
        "followup": "followup",
    }
)

workflow.add_edge("log", END)
workflow.add_edge("edit", END)
workflow.add_edge("search", END)
workflow.add_edge("summary", END)
workflow.add_edge("followup", END)

graph = workflow.compile()