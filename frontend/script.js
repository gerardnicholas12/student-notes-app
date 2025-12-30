const API = "http://127.0.0.1:8000";

// ---------------- GLOBAL STATE ----------------
let editingNoteId = null;

// ---------------- LOGIN ----------------
async function login() {
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;

  const res = await fetch(`${API}/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password })
  });

  if (!res.ok) {
    document.getElementById("error").innerText = "Invalid credentials";
    return;
  }

  const data = await res.json();
  localStorage.setItem("token", data.token);
  localStorage.setItem("username", username);

  window.location.href = "notes.html";
}

// ---------------- LOGOUT ----------------
function logout() {
  localStorage.clear();
  window.location.href = "index.html";
}

// ---------------- CREATE / UPDATE NOTE ----------------
async function createNote() {
  const token = localStorage.getItem("token");
  const title = document.getElementById("title").value.trim();
  const content = document.getElementById("content").value.trim();

  if (!title || !content) {
    alert("Please fill in both title and content");
    return;
  }

  // EDIT MODE → UPDATE
  if (editingNoteId !== null) {
    await fetch(`${API}/notes/${editingNoteId}`, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${token}`
      },
      body: JSON.stringify({ title, content })
    });

    cancelEdit();
  } 
  // CREATE MODE → POST
  else {
    await fetch(`${API}/notes`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${token}`
      },
      body: JSON.stringify({ title, content })
    });
  }

  document.getElementById("title").value = "";
  document.getElementById("content").value = "";

  loadNotes();
}

// ---------------- ENTER EDIT MODE ----------------
function editNote(id, title, content) {
  editingNoteId = id;

  document.getElementById("title").value = title;
  document.getElementById("content").value = content;

  document.getElementById("submit-btn").innerText = "Update Note";
  document.getElementById("form-title").innerText = "Edit Note";
  document.getElementById("cancel-btn").style.display = "inline-block";
}

// ---------------- CANCEL EDIT ----------------
function cancelEdit() {
  editingNoteId = null;

  document.getElementById("title").value = "";
  document.getElementById("content").value = "";

  document.getElementById("submit-btn").innerText = "Post Note";
  document.getElementById("form-title").innerText = "Write Your Notes";
  document.getElementById("cancel-btn").style.display = "none";
}

// ---------------- LOAD NOTES ----------------
async function loadNotes() {
  const token = localStorage.getItem("token");
  const username = localStorage.getItem("username");

  if (!token) {
    window.location.href = "index.html";
    return;
  }

  const userSpan = document.getElementById("username");
  if (userSpan && username) {
    userSpan.innerText = `Signed in as ${username}`;
  }

  const res = await fetch(`${API}/notes`, {
    headers: { "Authorization": `Bearer ${token}` }
  });

  const notes = await res.json();
  const div = document.getElementById("notes");
  div.innerHTML = "";

  if (notes.length === 0) {
    div.innerHTML = "<p>No notes uploaded yet.</p>";
    return;
  }

  notes.forEach(n => {
    div.innerHTML += `
      <div class="note">
        <h4>${n.title}</h4>
        <p>${n.content}</p>
        <small>by ${n.author}</small>

        ${
          n.author === username
            ? `<div class="actions">
                 <button class="edit" onclick="editNote(${n.id}, \`${n.title}\`, \`${n.content}\`)">Edit</button>
                 <button class="delete" onclick="deleteNote(${n.id})">Delete</button>
               </div>`
            : ""
        }
      </div>
    `;
  });
}

// ---------------- DELETE NOTE ----------------
async function deleteNote(noteId) {
  const token = localStorage.getItem("token");

  if (!confirm("Are you sure you want to delete this note?")) return;

  await fetch(`${API}/notes/${noteId}`, {
    method: "DELETE",
    headers: { "Authorization": `Bearer ${token}` }
  });

  loadNotes();
}

// ---------------- AUTO LOAD ----------------
if (window.location.pathname.includes("notes.html")) {
  loadNotes();
}
