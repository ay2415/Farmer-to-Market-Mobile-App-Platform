from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import or_
from uuid import UUID
from typing import List
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.database_models import User, Message
from app.schemas.schemas import MessageCreate, MessageResponse

router = APIRouter()

@router.post("", response_model=MessageResponse, status_code=status.HTTP_201_CREATED)
def send_message(
    msg_in: MessageCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    message = Message(
        sender_id=current_user.id,
        recipient_id=msg_in.recipient_id,
        order_id=msg_in.order_id,
        product_id=msg_in.product_id,
        message_text=msg_in.message_text
    )
    db.add(message)
    db.commit()
    db.refresh(message)
    return message

@router.get("/conversations")
def get_conversations(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Find all users current_user has exchanged messages with
    sent = db.query(Message.recipient_id).filter(Message.sender_id == current_user.id).distinct().all()
    received = db.query(Message.sender_id).filter(Message.recipient_id == current_user.id).distinct().all()
    
    user_ids = set([x[0] for x in sent] + [x[0] for x in received])
    
    conversations = []
    for uid in user_ids:
        partner = db.query(User).filter(User.id == uid).first()
        if partner:
            # Fetch latest message
            last_msg = db.query(Message).filter(
                or_(
                    (Message.sender_id == current_user.id) & (Message.recipient_id == uid),
                    (Message.sender_id == uid) & (Message.recipient_id == current_user.id)
                )
            ).order_by(Message.created_at.desc()).first()
            
            conversations.append({
                "partner_id": partner.id,
                "partner_name": partner.name,
                "partner_role": partner.role,
                "last_message": last_msg.message_text if last_msg else "",
                "timestamp": last_msg.created_at if last_msg else None
            })
            
    # Sort conversations by latest timestamp
    conversations.sort(key=lambda x: x["timestamp"] if x["timestamp"] else datetime.min, reverse=True)
    return conversations

@router.get("/thread/{user_id}", response_model=List[MessageResponse])
def get_chat_thread(
    user_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    messages = db.query(Message).filter(
        or_(
            (Message.sender_id == current_user.id) & (Message.recipient_id == user_id),
            (Message.sender_id == user_id) & (Message.recipient_id == current_user.id)
        )
    ).order_by(Message.created_at.asc()).all()
    
    # Mark messages from the other user as read
    unread = db.query(Message).filter(
        (Message.sender_id == user_id) & 
        (Message.recipient_id == current_user.id) & 
        (Message.read_at == None)
    ).all()
    
    for m in unread:
        m.read_at = datetime.utcnow()
    db.commit()
    
    return messages

from datetime import datetime
