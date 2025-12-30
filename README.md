#  Student Notes App

A full-stack Student Notes application built using **FastAPI**, **SQLite**, and **Vanilla JavaScript**.  
Students can log in, create notes, view shared notes, and edit or delete their own notes.

---

## 🚀 Features

- 🔐 User Authentication (Token-based)
- 📝 Create, Read, Update, Delete (CRUD) notes
- 👥 View notes shared by all students
- ✏️ Edit and  delete only your own notes
- 🎨 Clean and aesthetic UI (Purple & White theme)
- ⚡ FastAPI backend with SQLite database

---

##  Tech Stack

### Backend
- FastAPI
- SQLite
- Python

### Frontend
- HTML
- CSS
- JavaScript (Vanilla)
--
## PROJECT STRUCTURE 

 students-notes-app/
│
├── backend/
│ ├── main.py
│ ├── auth.py
│ ├── database.py
│ ├── models.py
│ └── app.db
│
├── frontend/
│ ├── index.html
│ ├── notes.html
│ ├── style.css
│ └── script.js
│
└── README.md


---

## How to Run the Project

### 1 Clone the repository
```bash
git clone https://github.com/<your-username>/student-notes-app.git
cd student-notes-app

## 2 Start Backend
cd backend
uvicorn main:app --reload

Backend will run at:
http://127.0.0.1:8000

## 3Run Frontend

Open frontend/index.html in browser
OR
Use Live Server in VS Code

🔑 Demo Login Credentials
Username: student1
Password: password123


📌 Future Improvements

Password hashing
JWT authentication
Search notes
Dark mode
PDF uploads

Author
Gerard Nicholas Paul