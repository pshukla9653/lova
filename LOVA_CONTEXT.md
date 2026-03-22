# LOVA AI -- FULL CONTEXT (MASTER FILE)

## 👤 Owner

Prashant Shukla

## 🚀 Project

LOVA (Loadverse AI System)

------------------------------------------------------------------------

# 📁 PROJECT STRUCTURE (VERY IMPORTANT)

D:/LOVA/

├── backend/ │ └── python-ai/ │ ├── main.py \# FastAPI backend (AI +
API) │ ├── voice.py \# Voice engine (future/full) │ ├── models/ \# AI
models (Ollama / Vosk) │ │ └── vosk/ \# Speech model │ └──
requirements.txt │ ├── frontend/ │ └── lova-ui/ │ ├── app/ │ │ └──
page.tsx \# Main UI │ ├── components/ \# (future) │ └── styles/ │ ├──
database/ │ └── lova.sql \# DB schema │ └── LOVA_CONTEXT.md \# THIS FILE
(MASTER MEMORY)

------------------------------------------------------------------------

# ⚙️ TECH STACK

Backend: - FastAPI - Ollama (local AI)

Models: - tinyllama → fast - phi → balanced - mistral → deep

Frontend: - Next.js (App Router) - Tailwind CSS

Database: - MySQL

------------------------------------------------------------------------

# 🧠 BACKEND FEATURES

-   /think → normal AI response
-   /think-stream → streaming response
-   /voice → voice endpoint (basic)

------------------------------------------------------------------------

# 💻 FRONTEND FEATURES

-   Chat UI (ChatGPT style)
-   Streaming text response
-   Auto scroll
-   Loader (thinking state)
-   Buttons disabled while processing
-   Voice button 🎤
-   Model selector:
    -   🤖 Auto
    -   ⚡ Fast
    -   🧠 Smart
    -   🔥 Deep

------------------------------------------------------------------------

# 🔁 MODEL MAPPING

Frontend → Backend → Ollama

-   Fast → tinyllama
-   Smart → phi
-   Deep → mistral
-   Auto → dynamic selection

------------------------------------------------------------------------

# ✅ CURRENT FEATURES

-   Multi-model AI working
-   Streaming response (typing effect)
-   Clean UI (dark theme)
-   Chat history display
-   Loader + UX feedback
-   Basic voice system
-   API stable

------------------------------------------------------------------------

# ⚠️ CURRENT LIMITATIONS

-   No intelligent memory (context not injected)
-   Voice not real (no STT/TTS full)
-   No personality engine
-   No long-term memory
-   No automation system

------------------------------------------------------------------------

# 🗄️ DATABASE (MySQL)

Table: chat_memory

Columns: - id - role (User / LOVA) - message - created_at

------------------------------------------------------------------------

# 🎯 NEXT TARGET

## 🔥 Memory V5

-   Context-aware AI
-   Past chat injection
-   User पहचान (Prashant)
-   Smart responses

## 🔥 Voice Upgrade

-   Speech-to-text (browser or local)
-   Text-to-speech (LOVA voice)

## 🔥 Multi-Brain System

-   Separate brains:
    -   Chat
    -   Memory
    -   Voice
    -   Actions

------------------------------------------------------------------------

# 🧠 SYSTEM RULES

-   No unnecessary dependencies
-   Prefer local AI (Ollama)
-   Keep system scalable
-   Build like product, not project
-   Always modular code

------------------------------------------------------------------------

# 🌍 FUTURE VISION

-   LOVA OS (AI Operating System)
-   Cross-platform (mobile + desktop)
-   Personal AI assistant (Jarvis level)
-   SaaS product

------------------------------------------------------------------------

# 📌 START COMMAND (IMPORTANT)

Always start new chat with:

"Continue LOVA build (Memory V5)"

Paste full context before asking anything.

------------------------------------------------------------------------

# 🔄 UPDATE RULE

After every major change: → Update this file

This file = single source of truth
