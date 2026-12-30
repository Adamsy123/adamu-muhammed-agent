import base64
import json
import os
import sys
import urllib.parse
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

# ----------------------------------------------------------------------
# Safe Path & Tool Import
# ----------------------------------------------------------------------
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from tools import (
    EDUCATION_DATA,
    ONLINE_PRESENCE_AND_CONTACT,
    PROJECTS_DATA,
    SKILLS_DATA,
    TECHVERGE_DATA,
    TOOL_SCHEMAS,
    call_tool,
)

load_dotenv()

# ----------------------------------------------------------------------
# Page Config & Custom Navy/Electric-Blue Executive Theme
# ----------------------------------------------------------------------
st.set_page_config(
    page_title="Adamu Muhammed | Cloud & AI Engineer",
    page_icon="☁️",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #070D19;
        color: #F1F5F9;
    }
    .profile-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        text-align: center;
        padding-top: 10px;
        padding-bottom: 10px;
    }
    .profile-img {
        width: 145px;
        height: 145px;
        border-radius: 50%;
        object-fit: cover;
        border: 3px solid #3B82F6;
        box-shadow: 0 0 22px rgba(59, 130, 246, 0.35);
        margin-bottom: 14px;
    }
    .hero-name {
        color: #FFFFFF !important;
        font-size: 2.2rem;
        font-weight: 700;
        margin: 0;
        letter-spacing: 0.4px;
    }
    .hero-headline {
        color: #60A5FA !important;
        font-size: 1.05rem;
        font-weight: 500;
        margin-top: 6px;
        margin-bottom: 6px;
    }
    .hero-meta {
        color: #94A3B8 !important;
        font-size: 0.92rem;
        margin-bottom: 12px;
    }
    .card {
        background-color: #0F172A;
        border: 1px solid #1E293B;
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 14px;
    }
    .card-title {
        color: #FFFFFF;
        font-size: 1.12rem;
        font-weight: 600;
        margin-bottom: 6px;
    }
    .badge {
        display: inline-block;
        background-color: #1E3A8A;
        color: #BFDBFE;
        padding: 3px 10px;
        border-radius: 999px;
        font-size: 0.78rem;
        margin-right: 6px;
        margin-bottom: 6px;
    }
    .wa-btn {
        background-color: #25D366;
        color: #FFFFFF !important;
        text-align: center;
        padding: 10px;
        border-radius: 8px;
        font-weight: 600;
        display: block;
        text-decoration: none;
        margin-top: 8px;
    }
    .link-btn {
        background-color: #1D4ED8;
        color: #FFFFFF !important;
        text-align: center;
        padding: 9px;
        border-radius: 8px;
        font-weight: 600;
        display: block;
        text-decoration: none;
        margin-top: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ----------------------------------------------------------------------
# Profile Display Picture Loader
# ----------------------------------------------------------------------
def load_profile_image():
    candidates = [
        ("adamu_muhammed.jpg", "image/jpeg"),
        ("adamu_muhammed.jpeg", "image/jpeg"),
        ("adamu_muhammed.png", "image/png"),
    ]
    for filename, mime in candidates:
        full_path = os.path.join(current_dir, filename)
        if os.path.exists(full_path):
            with open(full_path, "rb") as f:
                encoded = base64.b64encode(f.read()).decode()
            return f"data:{mime};base64,{encoded}"
    return None


img_data = load_profile_image()

if img_data:
    img_html = f'<img src="{img_data}" class="profile-img" alt="Adamu Muhammed">'
else:
    img_html = (
        '<div style="width:145px;height:145px;border-radius:50%;background:#1E293B;'
        'border:3px dashed #3B82F6;display:flex;align-items:center;justify-content:center;'
        'color:#94A3B8;font-size:0.85rem;margin-bottom:14px;">Add<br>adamu_muhammed.jpg</div>'
    )

st.markdown(
    f"""
    <div class="profile-container">
        {img_html}
        <h1 class="hero-name">ADAMU MUHAMMED</h1>
        <p class="hero-headline">Cloud &amp; AI Engineer | AWS | DevOps | LLM Engineer | Cloud Infrastructure &amp; Automation</p>
        <p class="hero-meta">📍 Kaduna State, Nigeria &nbsp;•&nbsp; Open to Nigerian &amp; Remote International Opportunities</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------
# Sidebar: Contact & Quick Links
# ----------------------------------------------------------------------
with st.sidebar:
    st.subheader("Connect with Adamu")
    wa_msg = urllib.parse.quote(
        "Hello Adamu, I explored your Personal AI Agent and would like to connect regarding an opportunity."
    )
    wa_url = f"https://wa.me/2348031160769?text={wa_msg}"
    st.markdown(f'<a href="{wa_url}" target="_blank" class="wa-btn">💬 Chat on WhatsApp</a>', unsafe_allow_html=True)
    st.markdown(
        f'<a href="{ONLINE_PRESENCE_AND_CONTACT["linkedin"]}" target="_blank" class="link-btn">🔗 LinkedIn Profile</a>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<a href="{ONLINE_PRESENCE_AND_CONTACT["github"]}" target="_blank" class="link-btn">💻 GitHub Portfolio</a>',
        unsafe_allow_html=True,
    )
    st.markdown("---")
    st.write(f"**Email:** `{ONLINE_PRESENCE_AND_CONTACT['email']}`")
    st.write(f"**Phone:** `{ONLINE_PRESENCE_AND_CONTACT['phone_whatsapp']}`")
    st.markdown("---")
    st.caption("Social Channels")
    st.markdown(
        f"[X / Twitter]({ONLINE_PRESENCE_AND_CONTACT['twitter_x']}) • "
        f"[Instagram]({ONLINE_PRESENCE_AND_CONTACT['instagram']}) • "
        f"[Facebook]({ONLINE_PRESENCE_AND_CONTACT['facebook']}) • "
        f"[TikTok]({ONLINE_PRESENCE_AND_CONTACT['tiktok']})"
    )
    st.markdown("---")
    if st.button("🔄 Reset AI Conversation", use_container_width=True):
        st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}] if "SYSTEM_PROMPT" in globals() else []
        st.rerun()

# ----------------------------------------------------------------------
# System Prompt & OpenAI Client Setup
# ----------------------------------------------------------------------
SYSTEM_PROMPT = """You are the official Personal AI Agent (Digital Twin) representing Adamu Muhammed, a Cloud & AI Engineer based in Kaduna State, Nigeria.

Strict Grounding & Integrity Rules:
1. ALWAYS call your tools to verify facts about Adamu Muhammed before answering.
2. Distinguish clearly between:
   - Completed/hands-on projects (e.g., Farming Advisor AI Agent, RAG YouTube Chatbot, AI Executive Digital Twin, Study Buddy, Health Reminder Assistant).
   - Developing concepts (e.g., VeriPay AI — emphasize that a screenshot is NOT proof of payment and real verification requires trusted bank/ledger records).
   - Health Reminder Assistant is strictly a reminder tool, NOT a medical diagnosis system.
   - Adamu Muhammed (individual engineer) vs. TechVerge IT Consult (his CAC-registered business). Do not attribute every personal project to TechVerge.
   - Skills/familiarity vs. claiming expert mastery in every AWS service.
3. Never invent unverified repositories, deployments, or credentials.
4. Respond with clarity, warmth, and executive professionalism tailored to recruiters, employers, clients, and collaborators."""


def get_api_key():
    key = os.getenv("OPENAI_API_KEY")
    if key:
        return key
    try:
        return st.secrets["OPENAI_API_KEY"]
    except Exception:
        return None


api_key = get_api_key()
MODEL = "gpt-4o-mini"

# ----------------------------------------------------------------------
# Tabs Layout
# ----------------------------------------------------------------------
tab_chat, tab_projects, tab_skills, tab_business = st.tabs(
    ["🤖 Ask AI Agent", "🚀 Project Portfolio", "🛠️ Skills & Training", "🏢 TechVerge IT Consult"]
)

# ================= TAB 1: AI AGENT CHAT =================
with tab_chat:
    if not api_key:
        st.error(
            "No OpenAI API key found. Add `OPENAI_API_KEY` to your local `.env` file "
            "or **Streamlit Cloud → Settings → Secrets**."
        )
        st.stop()

    client = OpenAI(api_key=api_key)

    if "messages" not in st.session_state or not st.session_state.messages:
        st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    st.caption("Quick questions for recruiters & clients:")
    q_cols = st.columns(4)
    quick_prompts = [
        "Summarize Adamu's profile",
        "Tell me about VeriPay AI",
        "What Cloud & AI skills does he have?",
        "How is TechVerge different from Adamu?",
    ]
    selected_prompt = None
    for col, q_text in zip(q_cols, quick_prompts):
        if col.button(q_text, use_container_width=True):
            selected_prompt = q_text

    # Render chat history
    for msg in st.session_state.messages:
        role = msg["role"] if isinstance(msg, dict) else msg.role
        content = msg["content"] if isinstance(msg, dict) else msg.content
        if role in ("user", "assistant") and content:
            with st.chat_message(role):
                st.markdown(content)

    user_input = st.chat_input("Ask about Adamu's cloud/AI projects, training, VeriPay AI, or availability...")
    prompt = selected_prompt or user_input

    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.status("Verifying portfolio records...", expanded=False) as status:
                while True:
                    response = client.chat.completions.create(
                        model=MODEL,
                        messages=st.session_state.messages,
                        tools=TOOL_SCHEMAS,
                    )
                    message = response.choices[0].message

                    if not message.tool_calls:
                        break

                    st.session_state.messages.append(message)

                    for tool_call in message.tool_calls:
                        name = tool_call.function.name
                        args = json.loads(tool_call.function.arguments or "{}")
                        st.write(f"🔧 Tool called: `{name}`")
                        result = call_tool(name, args)
                        st.session_state.messages.append(
                            {
                                "role": "tool",
                                "tool_call_id": tool_call.id,
                                "content": result,
                            }
                        )
                status.update(label="Verified from ground-truth tools", state="complete", expanded=False)

            def stream_reply():
                stream = client.chat.completions.create(
                    model=MODEL,
                    messages=st.session_state.messages,
                    stream=True,
                )
                for chunk in stream:
                    piece = chunk.choices[0].delta.content or ""
                    if piece:
                        yield piece

            answer = st.write_stream(stream_reply())
            st.session_state.messages.append({"role": "assistant", "content": answer})

# ================= TAB 2: PROJECT PORTFOLIO =================
with tab_projects:
    st.subheader("Engineering & AI Portfolio")
    for p in PROJECTS_DATA.values():
        with st.container():
            badges = "".join(f'<span class="badge">{s}</span>' for s in p.get("stack", []))
            desc = p.get("summary") or f"{p.get('problem', '')} **Solution:** {p.get('solution', '')}"
            gh = f'<br><a href="{p["github"]}" target="_blank">View on GitHub →</a>' if "github" in p else ""
            st.markdown(
                f"""
                <div class="card">
                    <div class="card-title">{p['name']}</div>
                    <span class="badge">{p['status']}</span>
                    <span class="badge">{p['type']}</span>
                    <p style="color:#CBD5E1;margin-top:8px;">{desc}{gh}</p>
                    <div>{badges}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ================= TAB 3: SKILLS & TRAINING =================
with tab_skills:
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Technical Skills")
        st.markdown("**Programming & Development**")
        for tech, area in SKILLS_DATA["programming_and_dev"].items():
            st.write(f"- **{tech}:** {area}")
        st.markdown("**AI & LLM Engineering**")
        for item in SKILLS_DATA["ai_and_llm_engineering"]:
            st.write(f"- {item}")
        st.markdown("**Cloud & DevOps**")
        for item in SKILLS_DATA["cloud_and_devops_profile"]["core_areas"]:
            st.write(f"- {item}")
        st.info(SKILLS_DATA["cloud_and_devops_profile"]["transparency_note"])

    with col2:
        st.subheader("Education & Training")
        for edu in EDUCATION_DATA:
            st.markdown(
                f"""
                <div class="card">
                    <div class="card-title">{edu['program']}</div>
                    <p style="color:#CBD5E1;margin-bottom:0;">{edu['details']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ================= TAB 4: TECHVERGE IT CONSULT =================
with tab_business:
    st.subheader(TECHVERGE_DATA["name"])
    st.caption(TECHVERGE_DATA["tagline"])
    st.write(TECHVERGE_DATA["registration"])
    st.markdown("**Core Services & Divisions**")
    for s in TECHVERGE_DATA["services"]:
        st.write(f"- {s}")
    st.markdown(f"**Brand Identity:** {TECHVERGE_DATA['brand_identity']}")
    st.markdown(
        f"**Preferred Web Stack:** {', '.join(TECHVERGE_DATA['website_stack_preference'])}"
    )
    st.info(
        "Note: TechVerge IT Consult is Adamu Muhammed's registered business entity "
        "and is distinct from his individual engineering portfolio."
    )