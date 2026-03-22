from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
import mysql.connector
import re

app = FastAPI()

# =========================
# CORS
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# DB CONNECTION
# =========================
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="lova"
    )

# =========================
# SAVE CHAT
# =========================
def save_chat(role, message):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO chat_memory (role, message) VALUES (%s, %s)",
        (role, message)
    )
    db.commit()
    db.close()

# =========================
# GET MEMORY
# =========================
def get_memory():
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT role, message FROM chat_memory ORDER BY id DESC LIMIT 5"
    )
    rows = cursor.fetchall()
    db.close()

    history = ""
    for r in reversed(rows):
        history += f"{r[0]}: {r[1]}\n"

    return history

# =========================
# PROFILE SAVE
# =========================
def save_profile(key, value):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("DELETE FROM user_profile WHERE key_name=%s", (key,))
    cursor.execute(
        "INSERT INTO user_profile (key_name, value) VALUES (%s, %s)",
        (key, value)
    )

    db.commit()
    db.close()

# =========================
# PROFILE GET
# =========================
def get_profile(key):
    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "SELECT value FROM user_profile WHERE key_name=%s LIMIT 1",
        (key,)
    )

    row = cursor.fetchone()
    db.close()

    return row[0] if row else None

# =========================
# EXTRACT DATA
# =========================
def extract_name(prompt):
    m = re.search(r"my name is (\w+)", prompt.lower())
    return m.group(1).capitalize() if m else None

def extract_like(prompt):
    m = re.search(r"i like (.+)", prompt.lower())
    return m.group(1).capitalize() if m else None

# =========================
# MODEL SELECT (FIXED)
# =========================
def get_model(prompt, mode):
    model_map = {
        "tiny": "tinyllama:latest",
        "smart": "phi:latest",
        "deep": "mistral:latest",
    }

    if mode == "auto":
        if len(prompt) < 20:
            return "tinyllama:latest"
        elif len(prompt) < 80:
            return "phi:latest"
        else:
            return "mistral:latest"

    return model_map.get(mode, "phi:latest")

# =========================
# RUN AI
# =========================
def run_ai(prompt, model):
    try:
        res = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )
        return res.json().get("response", "No response")
    except Exception as e:
        return f"❌ AI error: {str(e)}"

# =========================
# MAIN API
# =========================
@app.get("/think")
def think(prompt: str, model: str = "auto"):

    # select model
    model = get_model(prompt, model)

    # save user message
    save_chat("User", prompt)

    # ===== SAVE NAME =====
    name = extract_name(prompt)
    if name:
        save_profile("name", name)
        return {"response": f"Nice to meet you {name}"}

    # ===== SAVE LIKE =====
    like = extract_like(prompt)
    if like:
        save_profile("like", like)
        return {"response": f"Got it, you like {like}"}

    # ===== RECALL =====
    if "what is my name" in prompt.lower():
        name = get_profile("name")
        return {"response": f"Your name is {name}" if name else "I don't know yet"}

    if "what do i like" in prompt.lower():
        like = get_profile("like")
        return {"response": f"You like {like}" if like else "I don't know yet"}

    # ===== MEMORY CONTEXT =====
    memory = get_memory()

    name = get_profile("name")
    like = get_profile("like")

    context = memory

    if name:
        context += f"User name is {name}\n"
    if like:
        context += f"User likes {like}\n"

    final_prompt = context + "\nUser: " + prompt

    # ===== AI CALL =====
    response = run_ai(final_prompt, model)

    # save AI response
    save_chat("LOVA", response)

    return {"response": response}