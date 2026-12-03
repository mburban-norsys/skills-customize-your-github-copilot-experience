from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel

app = FastAPI(title="Books API")


class BookInput(BaseModel):
    title: str
    author: str
    year: int


class Book(BookInput):
    id: int


books: list[Book] = []
next_book_id = 1


@app.get("/books", response_model=list[Book])
def list_books():
    # TODO: Return the current collection.
    pass


@app.post("/books", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_book(book_input: BookInput):
    # TODO: Create a book, assign its ID, store it, and return it.
    pass


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    # TODO: Find and return the book, or raise HTTPException with status 404.
    pass


@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book_input: BookInput):
    # TODO: Replace the book's editable fields, or raise HTTPException with status 404.
    pass


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int):
    # TODO: Remove the book, or raise HTTPException with status 404.
    return Response(status_code=status.HTTP_204_NO_CONTENT)