# src/app/api/routes/users.py
from typing import List, Dict
from uuid import UUID, uuid4
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr

router = APIRouter(prefix="/users", tags=["users"])

# ====== Modelos ======
class UserBase(BaseModel):
    name: str
    email: EmailStr

class UserCreate(UserBase):
    pass

class UserRead(UserBase):
    id: UUID

# ====== “Base de datos” en memoria (demo) ======
USERS: Dict[UUID, UserRead] = {}

# ====== Endpoints ======
@router.post("", response_model=UserRead, status_code=201)
async def create_user(payload: UserCreate) -> UserRead:
    # Evitar emails duplicados
    if any(u.email == payload.email for u in USERS.values()):
        raise HTTPException(status_code=409, detail="Email already registered")
    user = UserRead(id=uuid4(), **payload.model_dump())
    USERS[user.id] = user
    return user

@router.get("", response_model=List[UserRead])
async def list_users() -> List[UserRead]:
    return list(USERS.values())

@router.get("/{user_id}", response_model=UserRead)
async def get_user(user_id: UUID) -> UserRead:
    user = USERS.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
