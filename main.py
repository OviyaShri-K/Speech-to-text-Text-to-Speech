from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # All origins allowed
    allow_credentials=True,
    allow_methods=["*"],      # GET, POST, PUT, DELETE, etc.
    allow_headers=["*"]       # All headers allowed
)

# Pydantic Model
class User(BaseModel):
    name: str
    age: int

# GET
@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI"
    }

# POST
@app.post("/user")
def create_user(user: User):
    return {
        "message": "User Created",
        "data": user
    }

# PUT
@app.put("/user/{id}")
def update_user(id: int, user: User):
    return {
        "message": "User Updated",
        "id": id,
        "data": user
    }

# DELETE
@app.delete("/user/{id}")
def delete_user(id: int):
    return {
        "message": "User Deleted",
        "id": id
    }