from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from app.config.database import Base

class LearningSession(Base):
    __tablename__ = "sessions"
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, unique=True, index=True)
    topic = Column(String, index=True)
    created_at = Column(DateTime, default=datetime.utcnow())
    message_count = Column(Integer, default=0)
