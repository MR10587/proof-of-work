from fastapi import FastAPI
from pydantic import BaseModel
import bcrypt


app = FastAPI()

class User(BaseModel):
    email: str
    password: str
    

users = []

@app.get("/health")
def health():
    return {"message": "ok"}


@app.post("/api/register")
def register(user: User):
    salt = bcrypt.gensalt()
    hash_password = bcrypt.hashpw(b"{user.password}", salt)

    user = {
        "id": 1,
        "email": user.email,
        "password": hash_password
    }

    users.append(user)

    return users