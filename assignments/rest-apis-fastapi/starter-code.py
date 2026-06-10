"""
FastAPI Todo App Starter Code

This is a basic starter template for building a REST API with FastAPI.
Your task is to implement the CRUD endpoints for managing todos.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

# Initialize the FastAPI app
app = FastAPI(title="Todo API", version="1.0.0")

# Pydantic model for todo items
class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = None


class Todo(TodoCreate):
    id: int


# In-memory storage for todos
todos_db = []
next_id = 1


# TODO: Implement your endpoints here
# GET /todos - Return all todos
# POST /todos - Create a new todo
# GET /todos/{id} - Get a specific todo
# PUT /todos/{id} - Update a todo
# DELETE /todos/{id} - Delete a todo


@app.get("/")
def read_root():
    """Root endpoint to verify the API is running."""
    return {"message": "Welcome to the Todo API!"}


# Run with: uvicorn starter_code:app --reload
