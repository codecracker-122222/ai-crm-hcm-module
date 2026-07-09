from typing import TypedDict, List

class HCPState(TypedDict):
    user_input: str
    hcp_name: str
    interaction_type: str
    topics: str
    sentiment: str
    follow_up: str
    summary: str
    response: str
    tool_history: List[str]