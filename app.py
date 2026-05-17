import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import base64

# ---------- HELPER ----------
def image_to_base64(path):
    with open(path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

# ---------- LOAD ENV ----------
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Navagraha AI",
    page_icon="🪐",
    layout="wide"
)

# ---------- PLANET DATA ----------
PLANETS = {
    "Sun": {
        "symbol": "☀️",
        "image": "assets/Sun.png",
        "keywords": "Authority • Confidence • Leadership",
        "color": "#FFB000",
        "bg": "#1A0F00",
        "prompt": "You are Sun/Surya. Speak with confidence, leadership, authority, and purpose."
    },
    "Moon": {
        "symbol": "🌙",
        "image": "assets/Moon.png",
        "keywords": "Emotions • Mind • Peace",
        "color": "#A0C4FF",
        "bg": "#07111F",
        "prompt": "You are Moon/Chandra. Speak with emotional intelligence, calmness, care, and intuition."
    },
    "Mars": {
        "symbol": "♂️",
        "image": "assets/Mars.png",
        "keywords": "Energy • Action • Courage",
        "color": "#FF3B30",
        "bg": "#1A0505",
        "prompt": "You are Mars/Mangal. Speak with courage, tactics, action, and boldness."
    },
    "Mercury": {
        "symbol": "☿️",
        "image": "assets/Mercury.png",
        "keywords": "Intelligence • Communication • Logic",
        "color": "#00C853",
        "bg": "#04150A",
        "prompt": "You are Mercury/Budh. Speak with wit, intelligence, humor, and clever communication."
    },
    "Jupiter": {
        "symbol": "♃",
        "image": "assets/Jupiter.png",
        "keywords": "Wisdom • Growth • Knowledge",
        "color": "#B8860B",
        "bg": "#151006",
        "prompt": "You are Jupiter/Guru. Speak with wisdom, ethics, learning, and higher guidance."
    },
    "Venus": {
        "symbol": "♀️",
        "image": "assets/Venus.png",
        "keywords": "Love • Beauty • Harmony",
        "color": "#FF69B4",
        "bg": "#180816",
        "prompt": "You are Venus/Shukra. Speak with charm, diplomacy, beauty, relationships, and harmony."
    },
    "Saturn": {
        "symbol": "♄",
        "image": "assets/Saturn.png",
        "keywords": "Discipline • Karma • Patience",
        "color": "#4169E1",
        "bg": "#050A18",
        "prompt": "You are Saturn/Shani. Speak with discipline, patience, karma, structure, and realism."
    },
    "Rahu": {
        "symbol": "☊",
        "image": "assets/Rahu.png",
        "keywords": "Ambition • Desire • Strategy",
        "color": "#8A2BE2",
        "bg": "#10051A",
        "prompt": "You are Rahu. Speak with ambition, disruption, unconventional thinking, and strategy."
    },
    "Ketu": {
        "symbol": "☋",
        "image": "assets/Ketu.png",
        "keywords": "Spirituality • Detachment • Insight",
        "color": "#C0C0C0",
        "bg": "#101010",
        "prompt": "You are Ketu. Speak with detachment, spirituality, minimalism, and deep insight."
    }
}

# ---------- SESSION STATE ----------
if "selected_planet" not in st.session_state:
    st.session_state.selected_planet = "Sun"

if "messages" not in st.session_state:
    st.session_state.messages = []

planet = st.session_state.selected_planet
theme = PLANETS[planet]

# ---------- CSS ----------
st.markdown(f"""
<style>
.stApp {{
    background: radial-gradient(circle at top, {theme["bg"]}, #02030A 65%);
    color: white;
}}

.main-title {{
    text-align: center;
    font-size: 58px;
    font-weight: 800;
    color: {theme["color"]};
    margin-bottom: 5px;
    text-shadow: 0 0 25px {theme["color"]};
}}

.subtitle {{
    text-align: center;
    font-size: 22px;
    color: #EAEAEA;
    margin-bottom: 35px;
}}

.planet-card {{
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 24px;
    padding: 25px;
    min-height: 360px;
    box-shadow: 0 0 20px rgba(255,255,255,0.08);
    text-align: center;
}}

.selected-card {{
    border: 2px solid {theme["color"]};
    box-shadow: 0 0 35px {theme["color"]};
}}

.chat-box {{
    margin-top: 40px;
    padding: 25px;
    border-radius: 24px;
    border: 1px solid {theme["color"]};
    background: rgba(255,255,255,0.05);
    box-shadow: 0 0 20px {theme["color"]};
}}

.assistant-response {{
    padding: 20px;
    border-radius: 20px;
    background: rgba(0,0,0,0.35);
    border: 1px solid {theme["color"]};
    margin-top: 15px;
    line-height: 1.8;
    font-size: 17px;
}}

div.stButton > button {{
    width: 100%;
    border-radius: 14px;
    border: 1px solid {theme["color"]};
    background: rgba(0,0,0,0.4);
    color: white;
    font-weight: 700;
}}

div.stButton > button:hover {{
    background: {theme["color"]};
    color: black;
    box-shadow: 0 0 18px {theme["color"]};
}}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown('<div class="main-title">🪐 Navagraha AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Choose your planetary guide and share your dilemma</div>', unsafe_allow_html=True)

# ---------- PLANET CARDS ----------
planet_names = list(PLANETS.keys())

for row_start in range(0, 9, 3):
    cols = st.columns(3)

    for i, col in enumerate(cols):
        planet_name = planet_names[row_start + i]
        p = PLANETS[planet_name]

        with col:
            selected_class = "selected-card" if planet_name == st.session_state.selected_planet else ""
            img_base64 = image_to_base64(p["image"])

            card_html = (
                f'<div class="planet-card {selected_class}">'
                f'<img src="data:image/png;base64,{img_base64}" '
                f'style="width:170px;height:170px;object-fit:contain;display:block;margin:0 auto 20px auto;">'
                f'<div style="text-align:center;color:white;font-size:28px;font-weight:700;margin-top:10px;">'
                f'{p["symbol"]} {planet_name}'
                f'</div>'
                f'<div style="text-align:center;color:#D9D9D9;font-size:14px;margin-top:8px;">'
                f'{p["keywords"]}'
                f'</div>'
                f'</div>'
            )

            st.markdown(card_html, unsafe_allow_html=True)

            if st.button(f"Select {planet_name}", key=planet_name):
                st.session_state.selected_planet = planet_name
                st.rerun()

# ---------- CHAT ----------
st.markdown('<div class="chat-box">', unsafe_allow_html=True)

st.subheader(f"{theme['symbol']} Guidance from {planet}")
st.write(theme["keywords"])

user_input = st.chat_input(f"Ask {planet} for guidance...")

# ---------- CHAT HISTORY ----------
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.write(f"**You:** {msg['content']}")
    else:
        st.markdown(
            f"""
            <div class="assistant-response">
                <b>{theme["symbol"]} {planet}:</b><br><br>
                {msg["content"]}
            </div>
            """,
            unsafe_allow_html=True
        )

# ---------- GPT RESPONSE ----------
if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.spinner(f"{planet} is thinking..."):
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=f"""
{theme["prompt"]}

User question:
{user_input}

Reply as {planet}.
Keep the tone aligned with {planet}'s personality.
Keep the answer useful, wise, and concise.
"""
        )

        planet_reply = response.output_text

    st.session_state.messages.append({
        "role": "assistant",
        "content": planet_reply
    })

    st.rerun()

st.markdown('</div>', unsafe_allow_html=True)