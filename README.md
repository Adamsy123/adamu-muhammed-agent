# ☁️🤖 Adamu Muhammed — Personal AI Agent (Digital Twin)

An interactive, tool-augmented **Personal AI Agent** representing **Adamu Muhammed** — *Cloud & AI Engineer | AWS | DevOps | LLM Engineer*.

Built with **Python**, **Streamlit**, and **OpenAI Function Calling**, this digital twin goes beyond static resumes or generic prompts by retrieving verified ground-truth data from structured Python tool schemas.

---

## ✨ Key Features

- **Grounded Tool-Calling Architecture (`tools.py`):** Explicit OpenAI JSON tool schemas separate verified hands-on projects, developing concepts (like VeriPay AI), training, and business identity to prevent hallucinations.
- **Executive Multi-Tab UI (`app.py`):**
  - **Ask AI Agent:** Streaming conversational interface with quick-prompt buttons for recruiters and clients.
  - **Project Portfolio:** Structured cards covering Farming Advisor AI, Health Reminder Assistant, VeriPay AI, RAG YouTube Chatbot, Study Buddy AI, and the Aliyu Saidu Executive Digital Twin.
  - **Skills & Training:** Transparent breakdown of Cloud, DevOps, AI/LLM skills, and verified certifications/programmes.
  - **TechVerge IT Consult:** Clear distinction between Adamu's individual engineering profile and his CAC-registered business.
- **Profile Display Picture Frame:** Automatically loads `adamu_muhammed.jpg` (or `.png`) as a circular navy/blue-accented portrait.
- **Direct Contact Integration:** Sidebar quick links for WhatsApp, LinkedIn, GitHub, Email, and social handles.

---

## 🏗️ Project Structure

```text
adamu-muhammed-agent/
├── app.py               # Streamlit frontend + multi-step agent loop
├── tools.py             # Ground-truth data + OpenAI Function schemas
├── adamu_muhammed.jpg   # Profile display picture
├── requirements.txt     # Python dependencies
├── .gitignore           # Excludes secrets and cache files
└── README.md            # Documentation