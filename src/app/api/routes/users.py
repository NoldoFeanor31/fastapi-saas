# src/app/api/routes/users.py
from typing import List
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr
from sqlmodel import Session, select

from app.core.db import get_session
from app.models.user import User

router = APIRouter(prefix="/users", tags=["users"])

# ===== Esquemas (I/O) =====
class UserCreate(BaseModel):
    name: str
    email: EmailStr

class UserRead(BaseModel):
    id: UUID
    name: str
    email: EmailStr

@router.post("", response_model=UserRead, status_code=201)
def create_user(payload: UserCreate, session: Session = Depends(get_session)) -> UserRead:
    # ¿email ya existe?
    exists = session.exec(select(User).where(User.email == payload.email)).first()
    if exists:
        raise HTTPException(status_code=409, detail="Email already registered")

    user = User(name=payload.name, email=payload.email)
    session.add(user)
    session.commit()
    session.refresh(user)
    return UserRead(id=user.id, name=user.name, email=user.email)

@router.get("", response_model=List[UserRead])
def list_users(session: Session = Depends(get_session)) -> List[UserRead]:
    users = session.exec(select(User)).all()
    return [UserRead(id=u.id, name=u.name, email=u.email) for u in users]

@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: UUID, session: Session = Depends(get_session)) -> UserRead:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return UserRead(id=user.id, name=user.name, email=user.email)
