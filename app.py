import streamlit as st
import json
from styles import load_styles

st.set_page_config(
    page_title="Kosovo Scholarship Finder",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True
if "page" not in st.session_state:
    st.session_state.page = "Home"

st.markdown(load_styles(st.session_state.dark_mode), unsafe_allow_html=True)

# NAVBAR — logo left, buttons center, toggle right
logo_col, space1, nav1, nav2, nav3, space2, toggle_col = st.columns([2, 0.25, 1, 1, 1, 1.75, 0.5])

with logo_col:
    st.markdown("### 🎓 KS Finder")

with nav1:
    if st.button("Home", use_container_width=True):
        st.session_state.page = "Home"
        st.rerun()

with nav2:
    if st.button("Browse", use_container_width=True):
        st.session_state.page = "Browse"
        st.rerun()

with nav3:
    if st.button("AI Finder", use_container_width=True):
        st.session_state.page = "AI Finder"
        st.rerun()

with toggle_col:
    icon = "🌙" if st.session_state.dark_mode else "☀️"
    if st.button(icon, key="theme_toggle"):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

st.markdown("---")

with open("scholarships.json", "r") as f:
    scholarships = json.load(f)

# HOME PAGE
if st.session_state.page == "Home":
    st.markdown('<div class="main-title">🎓 Kosovo Scholarship Finder</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">AI-powered scholarship matching for Kosovo students</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f'<div class="card"><div class="stat-number">{len(scholarships)}</div><div class="stat-label">Scholarships Available</div></div>', unsafe_allow_html=True)
    with col2:
        countries = len(set(s["country"] for s in scholarships))
        st.markdown(f'<div class="card"><div class="stat-number">{countries}</div><div class="stat-label">Countries</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="card"><div class="stat-number">AI</div><div class="stat-label">Powered Matching</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
### Why Kosovo Scholarship Finder?
Finding scholarships as a Kosovo student is hard. Information is scattered, deadlines are missed, and opportunities go unnoticed.
This platform solves that — one place, AI-powered, built for you.

**How it works:**
1. 🔎 Browse all available scholarships by country, level, or field
2. 🤖 Describe yourself to the AI and get personalized matches
3. 📋 Apply directly through the scholarship link
    """)

# BROWSE PAGE
elif st.session_state.page == "Browse":
    st.markdown("## 🔎 Browse Scholarships")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        regions = ["All"] + sorted(set(s["region"] for s in scholarships))
        region_filter = st.selectbox("Region", regions)
    with col2:
        country_list = ["All"] + sorted(set(s["country"] for s in scholarships))
        country_filter = st.selectbox("Country", country_list)
    with col3:
        level_list = ["All"] + sorted(set(s["level"] for s in scholarships))
        level_filter = st.selectbox("Level", level_list)
    with col4:
        field_list = ["All"] + sorted(set(s["field"] for s in scholarships))
        field_filter = st.selectbox("Field", field_list)

    filtered = [
        s for s in scholarships
        if (region_filter == "All" or s["region"] == region_filter)
        and (country_filter == "All" or s["country"] == country_filter)
        and (level_filter == "All" or s["level"] == level_filter)
        and (field_filter == "All" or s["field"] == field_filter)
    ]

    st.markdown(f"**{len(filtered)} scholarships found**")
    st.markdown("<br>", unsafe_allow_html=True)

    for s in filtered:
        st.markdown(f"""
        <div class="card">
            <h3>{s['name']}</h3>
            <span class="tag">🌍 {s['country']}</span>
            <span class="tag">🗺️ {s['region']}</span>
            <span class="tag">🎓 {s['level']}</span>
            <span class="tag">📚 {s['field']}</span>
            <span class="tag">⏰ {s['deadline']}</span>
            <br><br>
            <b>Provider:</b> {s['provider']}<br>
            <b>Notes:</b> {s['notes']}<br><br>
            <a href="{s['link']}" target="_blank" style="color:#1a73e8;">Apply Here →</a>
        </div>
        """, unsafe_allow_html=True)

# AI FINDER PAGE
elif st.session_state.page == "AI Finder":
    from openai import OpenAI
    from dotenv import load_dotenv
    import os
    load_dotenv()

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY"),
    )

    st.markdown("## 🤖 AI Scholarship Finder")
    st.markdown("Tell me about yourself and I'll match you with the best scholarships.")

    user_input = st.text_area(
        "Describe yourself:",
        placeholder="Example: I am a Kosovo student finishing my Bachelor's in Computer Science. I want to study a Master's in Europe, preferably in Germany. I am interested in AI.",
        height=150
    )

    if st.button("🔍 Find My Scholarships"):
        if user_input.strip() == "":
            st.warning("Please describe yourself first.")
        else:
            with st.spinner("Finding the best scholarships for you..."):
                scholarship_text = json.dumps(scholarships, indent=2)
                prompt = f"""
You are a scholarship advisor for Kosovo students.
Here is a list of available scholarships in JSON format:
{scholarship_text}

A student described themselves as:
{user_input}

Based on this, recommend the most suitable scholarships from the list.
For each recommendation explain why it fits the student.
Format your response clearly with scholarship name, why it fits, and the application link.
"""
                response = client.chat.completions.create(
                    model="google/gemini-2.5-flash",
                    max_tokens=1000,
                    messages=[{"role": "user", "content": prompt}]
                )
                st.markdown("### 🎯 Your Matches")
                st.markdown(response.choices[0].message.content)