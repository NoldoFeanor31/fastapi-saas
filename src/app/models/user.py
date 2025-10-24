# src/app/models/user.py
from uuid import UUID, uuid4
from sqlmodel import SQLModel, Field


class UserBase(SQLModel):
    name: str
    # define el índice y la unicidad aquí (en la base), NO lo redefinas en User
    email: str = Field(index=True, unique=True)


class User(UserBase, table=True):
    __tablename__ = "users"
    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
