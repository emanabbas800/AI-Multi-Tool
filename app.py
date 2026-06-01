import streamlit as st
from groq import Groq

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Multi-Tool",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Groq Client ──────────────────────────────────────────────────────────────
@st.cache_resource
def get_client(api_key: str):
    return Groq(api_key=api_key)

def ask_groq(prompt: str, temperature: float = 0.7, max_tokens: int = 1024) -> str:
    try:
        key = st.session_state.get("groq_key", "")
        if not key:
            return "❌ Please enter your Groq API Key in the sidebar first!"
        client = get_client(key)
        model = st.session_state.get("model", "llama-3.3-70b-versatile")
        resp = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ Error: {e}"

# ── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

:root {
    --primary: #6C3CE1;
    --accent:  #00D4AA;
    --bg:      #080C14;
    --card:    #111620;
    --border:  rgba(255,255,255,0.07);
    --text:    #E8EAF0;
    --muted:   #6B7280;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--bg) !important;
    color: var(--text) !important;
}

.stAppHeader, header { display: none !important; }

[data-testid="stSidebar"] {
    background: #0D1117 !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] * { color: var(--text) !important; }

.hero {
    background: linear-gradient(135deg, #1a0533 0%, #0a2a22 100%);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 32px 36px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 220px; height: 220px;
    background: radial-gradient(circle, rgba(108,60,225,0.3), transparent 70%);
    border-radius: 50%;
}
.hero::after {
    content: '';
    position: absolute;
    bottom: -40px; left: 30%;
    width: 160px; height: 160px;
    background: radial-gradient(circle, rgba(0,212,170,0.2), transparent 70%);
    border-radius: 50%;
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: 2.2rem;
    font-weight: 800;
    margin: 0 0 8px;
    background: linear-gradient(90deg, #fff 0%, var(--accent) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero p { color: #9CA3AF; margin: 0; font-size: 1rem; }

.card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 16px;
}
.card-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1.1rem;
    color: #fff;
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.result-box {
    background: #0A0E16;
    border: 1px solid rgba(0,212,170,0.2);
    border-left: 3px solid var(--accent);
    border-radius: 12px;
    padding: 18px 20px;
    white-space: pre-wrap;
    font-size: 0.95rem;
    line-height: 1.7;
    color: #E8EAF0;
    margin-top: 12px;
}

.step {
    display: flex;
    gap: 14px;
    align-items: flex-start;
    margin-bottom: 16px;
}
.step-num {
    background: linear-gradient(135deg, var(--primary), var(--accent));
    color: white;
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    width: 32px; height: 32px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.85rem;
    flex-shrink: 0;
}
.step-text { padding-top: 4px; color: #CBD5E1; line-height: 1.5; }

.tool-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 8px; }
.tool-card {
    background: #0D1117;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 12px 14px;
    font-size: 0.88rem;
    color: #9CA3AF;
}
.tool-card strong { color: #fff; display: block; margin-bottom: 2px; }

.api-box {
    background: rgba(0,212,170,0.05);
    border: 1px solid rgba(0,212,170,0.2);
    border-radius: 10px;
    padding: 10px 12px;
    font-size: 0.8rem;
    color: #6B7280;
    margin-top: 6px;
}

div.stButton > button:first-child {
    background: linear-gradient(135deg, var(--primary), #8B5CF6) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-family: 'DM Sans', sans-serif !important;
    padding: 0.55rem 1.4rem !important;
    transition: all 0.2s !important;
}
div.stButton > button:hover {
    background: linear-gradient(135deg, var(--accent), #00A884) !important;
    color: #000 !important;
    transform: translateY(-1px) !important;
}

.stTextInput > div > div > input,
.stTextArea textarea,
.stSelectbox > div > div {
    background: #0D1117 !important;
    color: #f2f2f2 !important;
    border-radius: 10px !important;
    border: 1px solid var(--border) !important;
    font-family: 'DM Sans', sans-serif !important;
}

.nav-label {
    font-family: 'Syne', sans-serif;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    color: var(--muted);
    text-transform: uppercase;
    padding: 8px 0 4px;
}
</style>
""", unsafe_allow_html=True)

# ── Session State ─────────────────────────────────────────────────────────────
if "model" not in st.session_state:
    st.session_state.model = "llama-3.3-70b-versatile"
if "temperature" not in st.session_state:
    st.session_state.temperature = 0.7
if "page" not in st.session_state:
    st.session_state.page = "🏠 Home"
if "groq_key" not in st.session_state:
    st.session_state.groq_key = ""

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 16px 0 8px;'>
        <div style='font-family:Syne,sans-serif; font-size:1.3rem; font-weight:800;
                    background:linear-gradient(90deg,#6C3CE1,#00D4AA);
                    -webkit-background-clip:text; -webkit-text-fill-color:transparent;'>
            🤖 AI Multi-Tool
        </div>
        <div style='color:#6B7280; font-size:0.75rem; margin-top:4px;'>Powered by Groq</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ── API Key Section ──
    st.markdown('<div class="nav-label">🔑 Groq API Key</div>', unsafe_allow_html=True)
    api_key = st.text_input(
        "Groq API Key",
        type="password",
        placeholder="gsk_...",
        label_visibility="collapsed",
        key="api_key_input"
    )
    if api_key:
        st.session_state.groq_key = api_key
        st.markdown("<div class='api-box'>✅ API Key added successfully!</div>", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class='api-box'>
            Get your free key at
            <a href='https://console.groq.com/keys' target='_blank' style='color:#00D4AA;'>console.groq.com/keys</a>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<div class="nav-label">Navigation</div>', unsafe_allow_html=True)

    pages = [
        "🏠 Home",
        "📝 Essay",
        "🎵 Poem",
        "🍽️ Recipe",
        "📖 Kids Story",
        "💼 Cover Letter",
        "🧠 Quiz",
        "🌍 Travel Planner",
    ]

    for p in pages:
        if st.button(p, key=f"nav_{p}", use_container_width=True):
            st.session_state.page = p

    st.markdown("---")
    st.markdown('<div class="nav-label">Info</div>', unsafe_allow_html=True)

    if st.button("❓ How to Use", key="nav_howto", use_container_width=True):
        st.session_state.page = "❓ How to Use"

    if st.button("⚙️ Settings", key="nav_settings", use_container_width=True):
        st.session_state.page = "⚙️ Settings"

    st.markdown("---")
    st.markdown(f"""
    <div style='font-size:0.75rem; color:#4B5563; text-align:center; padding:8px 0;'>
        Model: <span style='color:#00D4AA;'>{st.session_state.model.split('-')[0]}...</span><br>
        Temp: <span style='color:#6C3CE1;'>{st.session_state.temperature}</span>
    </div>
    """, unsafe_allow_html=True)

page = st.session_state.page

# ── Helper: render tool page ──────────────────────────────────────────────────
def tool_page(icon, title, subtitle, prompt_fn, placeholder, btn_label, file_prefix):
    st.markdown(f"""
    <div class="hero">
        <h1>{icon} {title}</h1>
        <p>{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f'<div class="card-title">{icon} Enter your topic</div>', unsafe_allow_html=True)

    topic = st.text_input("Topic", placeholder=placeholder, label_visibility="collapsed", key=f"input_{title}")

    col1, col2 = st.columns([0.2, 0.8])
    with col1:
        generate = st.button(btn_label, key=f"btn_{title}")

    st.markdown('</div>', unsafe_allow_html=True)

    if generate and topic:
        with st.spinner("✨ Generating..."):
            result = ask_groq(prompt_fn(topic), st.session_state.temperature)
        st.markdown(f'<div class="result-box">{result}</div>', unsafe_allow_html=True)
        st.download_button(
            "⬇️ Download Result",
            data=result.encode("utf-8"),
            file_name=f"{file_prefix}_{topic.replace(' ', '_')}.txt",
            use_container_width=True,
            key=f"dl_{title}"
        )
    elif generate and not topic:
        st.warning("⚠️ Please enter a topic first!")


# ── Pages ────────────────────────────────────────────────────────────────────

# HOME
if page == "🏠 Home":
    st.markdown("""
    <div class="hero">
        <h1>🤖 AI Multi-Tool</h1>
        <p>Your all-in-one AI assistant — powered by Groq's lightning-fast LLMs</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <div class="card-title">🚀 Available Tools</div>
        <div class="tool-grid">
            <div class="tool-card"><strong>📝 Essay</strong>Concise 100-word essays on any topic</div>
            <div class="tool-card"><strong>🎵 Poem</strong>Funny & rhyming kids poems</div>
            <div class="tool-card"><strong>🍽️ Recipe</strong>Delicious recipes with steps</div>
            <div class="tool-card"><strong>📖 Kids Story</strong>Fun stories for children</div>
            <div class="tool-card"><strong>💼 Cover Letter</strong>Professional job applications</div>
            <div class="tool-card"><strong>🧠 Quiz</strong>5 MCQs on any topic</div>
            <div class="tool-card"><strong>🌍 Travel Planner</strong>3-day trip itineraries</div>
            <div class="tool-card"><strong>⚙️ Settings</strong>Customize model & creativity</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <div class="card-title">⚡ Why This App?</div>
        <p style='color:#9CA3AF; line-height:1.7;'>
            Built with <strong style='color:#fff;'>Streamlit</strong> + 
            <strong style='color:#00D4AA;'>Groq API</strong> — 
            get AI-generated content in seconds. No OpenAI costs, no slow responses.
            Just fast, free, and powerful. 🚀
        </p>
    </div>
    """, unsafe_allow_html=True)

# HOW TO USE
elif page == "❓ How to Use":
    st.markdown("""
    <div class="hero">
        <h1>❓ How to Use</h1>
        <p>Get started in seconds — it's super simple!</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <div class="card-title">📋 Steps</div>
        <div class="step">
            <div class="step-num">1</div>
            <div class="step-text"><strong style='color:#fff;'>Add Your Groq API Key</strong><br>
            Enter your Groq API key in the sidebar on the left.<br>
            <span style='color:#6B7280; font-size:0.85rem;'>
            Get your free key at 👉 
            <a href='https://console.groq.com/keys' target='_blank' style='color:#00D4AA;'>console.groq.com/keys</a>
            </span></div>
        </div>
        <div class="step">
            <div class="step-num">2</div>
            <div class="step-text"><strong style='color:#fff;'>Choose a Tool</strong><br>
            From the sidebar, select any tool — Essay, Poem, Recipe, etc.</div>
        </div>
        <div class="step">
            <div class="step-num">3</div>
            <div class="step-text"><strong style='color:#fff;'>Enter a Topic</strong><br>
            Type your topic in the input box. Be specific for better results!<br>
            <span style='color:#6B7280; font-size:0.85rem;'>e.g., "Chicken Karahi", "Pakistan History", "Istanbul Turkey"</span></div>
        </div>
        <div class="step">
            <div class="step-num">4</div>
            <div class="step-text"><strong style='color:#fff;'>Click Generate</strong><br>
            Hit the button and wait a few seconds for your AI-generated content.</div>
        </div>
        <div class="step">
            <div class="step-num">5</div>
            <div class="step-text"><strong style='color:#fff;'>Download (Optional)</strong><br>
            Download your result as a .txt file to save or share.</div>
        </div>
        <div class="step">
            <div class="step-num">6</div>
            <div class="step-text"><strong style='color:#fff;'>Customize in Settings</strong><br>
            Change the AI model or creativity level from ⚙️ Settings.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <div class="card-title">💡 Tips for Best Results</div>
        <ul style='color:#9CA3AF; line-height:2; padding-left:18px;'>
            <li>Be <strong style='color:#fff;'>specific</strong> with topics — "Biryani recipe with saffron" is better than just "Biryani"</li>
            <li>For Cover Letter, mention the <strong style='color:#fff;'>job title + company</strong></li>
            <li>For Travel Planner, add the <strong style='color:#fff;'>country name</strong> too</li>
            <li>Increase <strong style='color:#fff;'>creativity</strong> in Settings for more unique outputs</li>
            <li>Quiz works best with <strong style='color:#fff;'>specific subjects</strong> like "Python Programming"</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# SETTINGS
elif page == "⚙️ Settings":
    st.markdown("""
    <div class="hero">
        <h1>⚙️ Settings</h1>
        <p>Customize your AI experience</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🤖 AI Model</div>', unsafe_allow_html=True)

    model = st.selectbox(
        "Choose Model",
        options=[
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant",
            "qwen/qwen3-32b",
            "openai/gpt-oss-20b",
        ],
        index=["llama-3.3-70b-versatile","llama-3.1-8b-instant","qwen/qwen3-32b","openai/gpt-oss-20b"].index(st.session_state.model),
        label_visibility="collapsed"
    )

    st.markdown("""
    <div style='font-size:0.82rem; color:#6B7280; margin-top:6px;'>
        🏆 <strong style='color:#fff;'>llama-3.3-70b</strong> — Best quality, slightly slower<br>
        ⚡ <strong style='color:#fff;'>llama-3.1-8b</strong> — Fastest responses<br>
        🧠 <strong style='color:#fff;'>qwen3-32b</strong> — Great for structured content<br>
        🔀 <strong style='color:#fff;'>gpt-oss-20b</strong> — Good for creative writing
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🎨 Creativity Level</div>', unsafe_allow_html=True)

    temp = st.slider(
        "Temperature",
        min_value=0.0, max_value=1.0,
        value=st.session_state.temperature,
        step=0.1,
        label_visibility="collapsed"
    )

    if temp <= 0.3:
        temp_label = "🎯 Focused & Precise"
    elif temp <= 0.6:
        temp_label = "⚖️ Balanced"
    elif temp <= 0.8:
        temp_label = "✨ Creative"
    else:
        temp_label = "🌈 Very Creative & Unpredictable"

    st.markdown(f'<div style="color:#00D4AA; font-size:0.9rem; margin-top:4px;">{temp_label}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("💾 Save Settings", key="save_settings"):
        st.session_state.model = model
        st.session_state.temperature = temp
        st.success("✅ Settings saved!")
        st.rerun()

# TOOL PAGES
elif page == "📝 Essay":
    tool_page("📝", "Essay Generator", "Get a concise 100-word essay on any topic instantly",
              lambda t: f"Write a concise, well-structured 100-word essay about: {t}",
              "e.g., Artificial Intelligence in Pakistan", "Generate Essay ✨", "essay")

elif page == "🎵 Poem":
    tool_page("🎵", "Poem Generator", "Fun and rhyming poems for kids",
              lambda t: f"Write a funny, rhyming poem for a 2-year-old about: {t}. Make it playful and fun!",
              "e.g., friendly robots", "Generate Poem 🎵", "poem")

elif page == "🍽️ Recipe":
    tool_page("🍽️", "Recipe Generator", "Get delicious recipes with ingredients and steps",
              lambda t: f"Give a simple and delicious recipe for {t}. Include: ingredients list and clear step-by-step cooking instructions.",
              "e.g., Chicken Karahi", "Get Recipe 🍽️", "recipe")

elif page == "📖 Kids Story":
    tool_page("📖", "Kids Story Generator", "Short and fun stories for children aged 4-8",
              lambda t: f"Write a short fun kids story (150 words) about {t}. Use simple language for children aged 4-8. End with a moral.",
              "e.g., a brave little cat", "Generate Story 📖", "story")

elif page == "💼 Cover Letter":
    tool_page("💼", "Cover Letter Writer", "Professional cover letters for job applications",
              lambda t: f"Write a professional, concise 150-word cover letter for someone applying as: {t}. Make it enthusiastic and highlight key skills.",
              "e.g., Software Engineer at Google", "Write Cover Letter 💼", "cover_letter")

elif page == "🧠 Quiz":
    tool_page("🧠", "Quiz Generator", "Generate 5 MCQs with answers on any topic",
              lambda t: f"Generate 5 multiple choice questions (MCQs) about {t}. For each question give 4 options (A,B,C,D) and mention the correct answer.",
              "e.g., Pakistan History", "Generate Quiz 🧠", "quiz")

elif page == "🌍 Travel Planner":
    tool_page("🌍", "Travel Planner", "Get a detailed 3-day travel itinerary for any destination",
              lambda t: f"Create a detailed 3-day travel itinerary for {t}. Include must-visit places, local food to try, and travel tips for each day.",
              "e.g., Istanbul Turkey", "Plan My Trip 🌍", "travel")