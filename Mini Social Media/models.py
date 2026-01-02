from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    username: str
    email: str

class Post(BaseModel):
    id: int
    username: str
    title: str
    content: str
    image_filename: Optional[str] = None
    likes: int = 0
