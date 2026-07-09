from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database import Base, engine
import models
from workflow.graph import graph

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI CRM HCP Module")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    user_input: str
    hcp_name: str = ""
    interaction_type: str = ""
    topics: str = ""
    sentiment: str = ""
    follow_up: str = ""


@app.get("/")
def home():
    return {
        "message": "AI CRM Backend Running"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        state = {
            "user_input": request.user_input,
            "hcp_name": request.hcp_name,
            "interaction_type": request.interaction_type,
            "topics": request.topics,
            "sentiment": request.sentiment,
            "follow_up": request.follow_up,
            "summary": "",
            "response": "",
            "tool_history": [],
        }

        result = graph.invoke(state)

        return {
            "response": result.get("response", "Success")
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))