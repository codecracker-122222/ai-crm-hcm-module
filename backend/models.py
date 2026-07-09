from sqlalchemy import Column, Integer, String
from database import Base


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_name = Column(String(100), nullable=False)
    interaction_type = Column(String(100), nullable=False)
    topics = Column(String(255), nullable=False)
    sentiment = Column(String(50), nullable=False)
    follow_up = Column(String(255), nullable=True)