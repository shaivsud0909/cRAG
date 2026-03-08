from pydantic import BaseModel


class user(BaseModel):
    username:str
    password:str

class ChatRequest(BaseModel):
    query: str    