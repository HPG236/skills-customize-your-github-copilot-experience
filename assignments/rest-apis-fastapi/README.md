# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn how to build a simple REST API using FastAPI, a modern Python web framework. You'll create endpoints to handle HTTP requests, work with data models, and understand the basics of API design with request/response handling.

## 📝 Tasks

### 🛠️	Create a Basic Todo API

#### Description
Build a simple REST API using FastAPI that manages a list of todo items. Implement endpoints that allow users to create, read, update, and delete (CRUD) todos stored in memory.

#### Requirements
Completed program should:

- Create a FastAPI application with a list to store todos in memory
- Implement a GET `/todos` endpoint that returns all todos
- Implement a POST `/todos` endpoint that accepts a todo item (with a title and optional description) and returns the created todo with an ID
- Implement a GET `/todos/{id}` endpoint that returns a specific todo by ID or raises a 404 error if not found
- Implement a PUT `/todos/{id}` endpoint that updates a todo's details
- Implement a DELETE `/todos/{id}` endpoint that removes a todo
- Use Pydantic models to define request/response schemas
- Include basic error handling (404 for missing items)

#### Example
```python
# GET /todos
# Response: [{"id": 1, "title": "Learn FastAPI", "description": "..."}]

# POST /todos
# Request: {"title": "Build an API", "description": "Create REST endpoints"}
# Response: {"id": 2, "title": "Build an API", "description": "..."}

# GET /todos/1
# Response: {"id": 1, "title": "Learn FastAPI", "description": "..."}

# DELETE /todos/1
# Response: {"message": "Todo deleted"}
```

### 🛠️	Optional: Enhancements

#### Description
Add advanced features to improve the API's functionality and robustness.

#### Requirements

- Add query parameters to filter todos (e.g., `/todos?completed=true`)
- Add a `completed` boolean field to todos and implement status updates
- Implement request validation with appropriate HTTP status codes (400, 422)
- Add a startup event to populate initial todos or run migrations
