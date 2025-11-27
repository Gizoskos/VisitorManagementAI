from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base
from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime


class Visitor(Base):
    __tablename__ = "visitors"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String(255), nullable=True)
    email = Column(String(255), unique=True, index=True, nullable=True)
    company = Column(String(255), nullable=True)
    is_recognized = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    interactions = relationship(
        "Interaction",
        back_populates="visitor",
        cascade="all, delete-orphan"
    )


class VisitorCreate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    company: Optional[str] = None
    is_recognized: bool = False


class VisitorRead(BaseModel):
    id: int
    name: Optional[str] = None
    email: Optional[str] = None
    company: Optional[str] = None
    is_recognized: bool
    created_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)
