from pydantic import BaseModel
from enum import Enum

class Library (BaseModel):
    name: str
    author: str
    no: int
    bookStatus: str


class BookPatch(BaseModel):
    bookStatus: BookStatus

class BookPatchid(BaseModel):
    id: int

class BookDelete(BaseModel):
    name: str

class BookStatus (str, Enum):
    placed= "placed"
    borrowed= "borrowed"
