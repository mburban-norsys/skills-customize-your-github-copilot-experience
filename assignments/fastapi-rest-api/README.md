# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI. You will define request and response models, create CRUD endpoints, and use appropriate HTTP status codes and error responses.

## 📝 Tasks

### 🛠️ Create and List Books

#### Description
Complete the starter code to create a FastAPI application for managing a collection of books. Add endpoints to list all books and create a book, then run the app locally and inspect its interactive documentation.

#### Requirements
Completed program should:

- Define Pydantic models for book data and new-book requests
- Return all books from `GET /books`
- Add a book through `POST /books` and return the created book with HTTP status `201`
- Run with Uvicorn and expose interactive API documentation at `/docs`


### 🛠️ Add Book Detail and Editing Routes

#### Description
Extend the API so clients can retrieve, update, and delete an individual book by its ID. Handle requests for IDs that do not exist.

#### Requirements
Completed program should:

- Return one book from `GET /books/{book_id}`
- Update a book through `PUT /books/{book_id}`
- Delete a book through `DELETE /books/{book_id}` and return HTTP status `204`
- Return HTTP status `404` with a clear detail message when a book ID does not exist
- Verify each route using the interactive documentation at `/docs`