from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

users = []

# 👇 Define structure
class User(BaseModel):
    name: str
    age: int

@app.get("/users")
def get_users():
    return users

@app.post("/users")
def add_user(user: User):
    users.append(user.dict())
    return {"message": "User added", "total": len(users)}