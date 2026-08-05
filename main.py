from fastapi import FastAPI, HTTPException, status
from typing import Any
from database import *
from schema import *


app= FastAPI()

db= Database()


@app.post("/library")
def createBooks(data: Library)-> dict[str, Any]:
    new_id= db.create(data)
    return {"id": new_id}

@app.get("/library")
def getBooks(id: int):
    book= db.get(id)
    if book is None:
        raise HTTPException (status_code=404, detail=f"id #{id} not found")
    return book

@app.patch("/library")
def patchBook(id:int, book:BookPatch):
    updated_book=db.patch(id, book)
    if updated_book is None:
        raise HTTPException(status_code=404, detail=f"id #{id} is not found")
    return updated_book

@app.patch("/libraryId")
def patchId(id:int, book:BookPatchid):
    updated_book=db.patchId(id, book.id)
    if updated_book is None:
        raise HTTPException(status_code=404, detail=f"id #{id} is not found")
    return updated_book

@app.put("/library")
def updateBook(id:int, book:Library):
    updated_book= db.put(id, book)
    if updated_book is None:
        raise HTTPException(status_code=404, detail=f"id #{id} is not found")
    return updated_book

@app.delete("/library")
def deleteBook(id: int) -> dict[str, Any]:
    db.delete(id)
    return{
        "detail": f"book of id #{id} is deleted successfully.."
    }

