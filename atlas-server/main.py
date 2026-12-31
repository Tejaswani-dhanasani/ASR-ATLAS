"""Starter backend: FastAPI + SQLite with create, read, update and delete."""
import sqlite3
from contextlib import closing

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

DB_FILE = "app.db"


def run(sql, params=()):
    """Run one query. Returns (rows, last inserted id, affected row count)."""
    with closing(sqlite3.connect(DB_FILE)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:  # commits on success
            cur = conn.execute(sql, params)
            rows = [dict(r) for r in cur.fetchall()]
            return rows, cur.lastrowid, cur.rowcount


run("""CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT ''
)""")

app = FastAPI(title="My Project API")

# Lets a local React app (Vite or CRA) call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Item(BaseModel):
    name: str = Field(min_length=1)
    description: str = ""


@app.get("/")
def home():
    return {"message": "Backend is running"}


@app.get("/items")
def list_items():
    return run("SELECT * FROM items")[0]


@app.get("/items/{item_id}")
def get_item(item_id: int):
    rows = run("SELECT * FROM items WHERE id = ?", (item_id,))[0]
    if not rows:
        raise HTTPException(404, "Item not found")
    return rows[0]


@app.post("/items", status_code=201)
def create_item(item: Item):
    new_id = run(
        "INSERT INTO items (name, description) VALUES (?, ?)",
        (item.name, item.description),
    )[1]
    return {"id": new_id, **item.model_dump()}


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    count = run(
        "UPDATE items SET name = ?, description = ? WHERE id = ?",
        (item.name, item.description, item_id),
    )[2]
    if count == 0:
        raise HTTPException(404, "Item not found")
    return {"id": item_id, **item.model_dump()}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if run("DELETE FROM items WHERE id = ?", (item_id,))[2] == 0:
        raise HTTPException(404, "Item not found")
    return {"message": "Deleted"}