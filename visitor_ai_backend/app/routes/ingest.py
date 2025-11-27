from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any
from app.core.database import get_db
from sqlalchemy.orm import Session
from app.models.visitor import Visitor, VisitorCreate, VisitorRead
from app.models.interaction import Interaction, InteractionCreate, InteractionRead
from app.services.stt_service import STTService
from app.services.llm_service import LLMService
from app.services.notification_service import NotificationService

router = APIRouter()

# payloads
class IngestPayload(BaseModel):
    visitor: Optional[VisitorCreate]
    text: Optional[str]
    audio_base64: Optional[str]
    metadata: Optional[Dict[str, Any]]


@router.post("/ingest", response_model=InteractionRead)
def ingest(payload: IngestPayload, db: Session = Depends(get_db)):
    stt = STTService()
    llm = LLMService()
    notifier = NotificationService()

    # get or create visitor
    visitor_obj = None
    if payload.visitor and payload.visitor.email:
        visitor_obj = db.query(Visitor).filter(Visitor.email == payload.visitor.email).first()
    if not visitor_obj and payload.visitor:
        visitor_obj = Visitor(name=payload.visitor.name, email=payload.visitor.email, company=payload.visitor.company)
        db.add(visitor_obj)
        db.commit()
        db.refresh(visitor_obj)

    # obtain text
    text = payload.text
    if not text and payload.audio_base64:
        text = stt.transcribe(payload.audio_base64)

    if not text:
        raise HTTPException(status_code=400, detail="No text or audio provided")

    # analyze/augment text via LLM
    summary = llm.summarize(text)

    # create interaction
    interaction = Interaction(visitor_id=visitor_obj.id if visitor_obj else None, type="message", content=summary)
    db.add(interaction)
    db.commit()
    db.refresh(interaction)

    # send notification (async in real app)
    notifier.send_notification({"visitor": visitor_obj.email if visitor_obj else None, "summary": summary})

    return interaction
