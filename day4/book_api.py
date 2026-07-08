from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel

app=FastAPI()

books={
    1:"python programming",
    2:"c programming",
    3:"html,css and JS",
    4:"java programming"
}


@app.get("/books/{book_id}")
def get_books(book_id:int):
    if book_id not in books:
        raise HTTPException(
            status_code=404,
            detail="book not found"
        )
    return{
        "book_id":book_id,
        "book_name":books[book_id]
    }