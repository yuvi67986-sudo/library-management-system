import sqlite3
from typing import Any
from schema import *




class Database:
    def __init__(self):
        self.conn= sqlite3.connect("sqlite.db",
                                   check_same_thread=False)
        self.cur= self.conn.cursor()

        self.create_table()

    def create_table(self):

        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS libraryTable(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        author TEXT,
        no INTEGER,
        bookStatus TEXT
        )
        """)
        self.conn.commit()

    def create (self, book: Library) -> int:
        self.cur.execute("""
        INSERT INTO libraryTable (name, author, no, bookStatus)
        VALUES (:name, :author, :no, :bookStatus)
        """,{
            "name": book.name,
            "author": book.author,
            "no": book.no,
            "bookStatus": book.bookStatus
        })

        self.conn.commit()

        if self.cur.lastrowid is None:
            raise RuntimeError ("failed to create book.")
        return self.cur.lastrowid


    def get(self, id: int):
        self.cur.execute("""
        SELECT * FROM libraryTable
        WHERE id = ?
        """, (id,))

        row= self.cur.fetchone()

        return {
            "id": row[0],
            "name": row[1],
            "author": row[2],
            "no": row[3],
            "bookStatus": row[4]
        } if row else None


    def patch(self, id:int, book: BookPatch):
        self.cur.execute("""
        UPDATE libraryTable SET bookStatus= :bookStatus
        WHERE id = :id
        """,{
            "id": id,
            "bookStatus": book.bookStatus.value
        })
        self.conn.commit()
        return self.get(id)

    def patchId(self, old_id:int, new_id: int):
        self.cur.execute("""
        UPDATE libraryTable SET id= :new_id
        WHERE id = :old_id
        """,{
            "old_id": old_id,
            "new_id": new_id
        })
        self.conn.commit()
        return self.get(new_id)

    def put(self, id:int , book:Library):
        self.cur.execute("""
        UPDATE libraryTable SET 
        name=:name, 
        author= :author, 
        no=:no, 
        bookStatus=:bookStatus
        WHERE id=:id
        """,{
            "id": id,
            "name": book.name,
            "author": book.author,
            "no": book.no,
            "bookStatus": book.bookStatus
        })
        self.conn.commit()

        if self.cur.rowcount==0:
            return None
        return self.get(id)

    

    def delete(self, id:int):
        self.cur.execute("""
        DELETE FROM libraryTable
        WHERE id= ?
        """, (id,))
        self.conn.commit()

    def close(self):
        self.conn.close()

