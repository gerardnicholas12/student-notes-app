from fastapi import FastAPI, Depends, HTTPException
from database import get_db, create_tables
from models import LoginRequest, NoteCreate
from auth import create_token, get_current_user
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow all (for development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# create DB tables on startup
create_tables()


# -------------------- LOGIN --------------------
@app.post("/login")
def login(data: LoginRequest):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (data.username, data.password)
    )
    user = cursor.fetchone()
    conn.close()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token(user["id"])
    return {"token": token}


# -------------------- TEST AUTH --------------------
@app.get("/protected")
def protected_route(user_id: int = Depends(get_current_user)):
    return {
        "message": "You are authorized",
        "user_id": user_id
    }


# -------------------- SEED USER --------------------
@app.on_event("startup")
def seed_user():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
        ("student1", "password123")
    )
    conn.commit()
    conn.close()


# -------------------- CREATE NOTE (MISSING PART) --------------------
@app.post("/notes")
def create_note(
    note: NoteCreate,
    user_id: int = Depends(get_current_user)
):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notes (title, content, user_id) VALUES (?, ?, ?)",
        (note.title, note.content, user_id)
    )

    conn.commit()
    conn.close()

    return {"message": "Note created successfully"}


# -------------------- GET ALL NOTES --------------------
@app.get("/notes")
def get_notes(user_id: int = Depends(get_current_user)):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            notes.id,
            notes.title,
            notes.content,
            users.username AS author
        FROM notes
        JOIN users ON notes.user_id = users.id
        ORDER BY notes.id DESC
    """)

    notes = cursor.fetchall()
    conn.close()

    return notes


# -------------------- UPDATE NOTE (OWNER ONLY) --------------------
@app.put("/notes/{note_id}")
def update_note(
    note_id: int,
    note: NoteCreate,
    user_id: int = Depends(get_current_user)
):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id FROM notes WHERE id=?",
        (note_id,)
    )
    existing_note = cursor.fetchone()

    if not existing_note:
        conn.close()
        raise HTTPException(status_code=404, detail="Note not found")

    if existing_note["user_id"] != user_id:
        conn.close()
        raise HTTPException(status_code=403, detail="Not allowed to edit this note")

    cursor.execute(
        "UPDATE notes SET title=?, content=? WHERE id=?",
        (note.title, note.content, note_id)
    )

    conn.commit()
    conn.close()

    return {"message": "Note updated successfully"}


# -------------------- DELETE NOTE (OWNER ONLY) --------------------
@app.delete("/notes/{note_id}")
def delete_note(
    note_id: int,
    user_id: int = Depends(get_current_user)
):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id FROM notes WHERE id=?",
        (note_id,)
    )
    existing_note = cursor.fetchone()

    if not existing_note:
        conn.close()
        raise HTTPException(status_code=404, detail="Note not found")

    if existing_note["user_id"] != user_id:
        conn.close()
        raise HTTPException(status_code=403, detail="Not allowed to delete this note")

    cursor.execute(
        "DELETE FROM notes WHERE id=?",
        (note_id,)
    )

    conn.commit()
    conn.close()

    return {"message": "Note deleted successfully"}
