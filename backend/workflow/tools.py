from langchain_core.tools import tool
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Interaction


@tool
def log_interaction(
    hcp_name: str,
    interaction_type: str,
    topics: str,
    sentiment: str,
    follow_up: str,
):
    """Log a new HCP interaction."""

    db: Session = SessionLocal()

    interaction = Interaction(
        hcp_name=hcp_name,
        interaction_type=interaction_type,
        topics=topics,
        sentiment=sentiment,
        follow_up=follow_up,
    )

    db.add(interaction)
    db.commit()
    db.refresh(interaction)
    db.close()

    return f"Interaction saved successfully. ID: {interaction.id}"


@tool
def edit_interaction(
    interaction_id: int,
    follow_up: str,
):
    """Edit follow-up of an interaction."""

    db: Session = SessionLocal()

    interaction = (
        db.query(Interaction)
        .filter(Interaction.id == interaction_id)
        .first()
    )

    if not interaction:
        db.close()
        return "Interaction not found."

    interaction.follow_up = follow_up

    db.commit()
    db.close()

    return "Interaction updated successfully."


@tool
def search_hcp(hcp_name: str):
    """Search interactions by HCP name."""

    db: Session = SessionLocal()

    records = (
        db.query(Interaction)
        .filter(Interaction.hcp_name == hcp_name)
        .all()
    )

    db.close()

    if not records:
        return "No interactions found."

    result = []

    for r in records:
        result.append(
            {
                "id": r.id,
                "hcp_name": r.hcp_name,
                "interaction_type": r.interaction_type,
                "topics": r.topics,
                "sentiment": r.sentiment,
                "follow_up": r.follow_up,
            }
        )

    return result


@tool
def summarize_interaction(text: str):
    """Return interaction text for LLM summarization."""
    return text


@tool
def suggest_followup(topic: str):
    """Suggest a follow-up action."""
    return f"Suggested follow-up: Schedule another meeting regarding {topic}."