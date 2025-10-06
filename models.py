from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

# ✅ User model
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str
    progress: int = 0
    streak: int = 0

    favorites: list["Favorite"] = Relationship(back_populates="user")

# ✅ Word model
class Word(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    language: str
    word: str
    meaning: str
    example: str

    favorites: list["Favorite"] = Relationship(back_populates="word")

# ✅ Favorite model (many-to-one relation)
class Favorite(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    word_id: int = Field(foreign_key="word.id")

    user: Optional[User] = Relationship(back_populates="favorites")
    word: Optional[Word] = Relationship(back_populates="favorites")
