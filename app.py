import streamlit as st

st.set_page_config(page_title="AtmosIQ", page_icon="🌫️", layout="wide", initial_sidebar_state="expanded")

bg = "#0a0e1a"
card_bg = "#151b2e"
text = "#e2e8f0"
subtext = "#94a3b8"
accent = "#6366f1"
accent_hover = "#4f46e5"
border = "rgba(148, 163, 184, 0.1)"

st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&family=Orbitron:wght@700;900&display=swap');
    
    * {{ font-family: 'Poppins', sans-serif; }}
    .stApp {{ background: {bg}; color: {text}; }}
    
    header {{visibility: hidden;}}

    [data-testid="stSidebar"] {{
        background: {card_bg};
        border-right: 1px solid {border};
    }}

    .hero {{
        display: flex;
        flex-direction: column;
        align-items: center;
        text-align: center;
        padding: 3rem 2rem 1rem 2rem;
    }}
    
    .hero h1 {{
        font-family: 'Orbitron', sans-serif !important;
        font-size: clamp(2.5rem, 6vw, 5rem);
        background: linear-gradient(135deg, {accent}, #8b5cf6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }}

    .features {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
        gap: 1.5rem;
        padding: 2rem;
        max-width: 1200px;
        margin: 0 auto;
    }}
    
    .feature-card {{
        background: {card_bg};
        border: 1px solid {border};
        border-radius: 15px;
        padding: 1.5rem;
        transition: 0.3s;
    }}
    
    .feature-card .emoji {{
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }}
    
    div[data-testid="stPopover"] > button {{
        background: linear-gradient(135deg, {accent}, {accent_hover}) !important;
        border-radius: 50px !important;
        color: white !important;
        font-weight: 600 !important;
        padding: 0.6rem 2rem !important;
    }}
</style>
""", unsafe_allow_html=True)

top_left, top_right = st.columns([10, 1.5])
with top_right:
    if st.button("ℹ️ About", key="top_abt", use_container_width=True):
        st.switch_page("pages/0_About.py")

st.markdown(f"""
<div class="hero">
    <div style="padding: 0.5rem 1.5rem; background: {accent}15; border: 1px solid {accent}40; border-radius: 50px; color: {accent}; font-size: 0.8rem; margin-bottom: 1rem;">
        AI-POWERED ATMOSPHERIC INTELLIGENCE
    </div>
    <h1>AtmosIQ</h1>
    <p style="font-size: 1.4rem; color: {subtext}; margin-top: 10px;">Intelligence for the air you breathe.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
c1, c2, c3 = st.columns([1, 1.2, 1])
with c2:
    with st.popover("🚀 Get Started", use_container_width=True):
        st.markdown("<p style='color:gray; font-size:0.9rem;'>Explore Features:</p>", unsafe_allow_html=True)
        if st.button("📍 Live AQI & Trends", use_container_width=True, key="pop_live"):
            st.switch_page("pages/1_Live_AQI_Trends.py")
        if st.button("🔮 28-Day Forecast", use_container_width=True, key="pop_fc"):
            st.switch_page("pages/3_28_Day_Predictions.py")
        if st.button("💚 Health Advisory", use_container_width=True, key="pop_health"):
            st.switch_page("pages/4_Health_Advice.py")

st.markdown(f"""
<div class="features">
    <div class="feature-card">
        <div class="emoji">📍</div>
        <h3 style="color:{accent}; margin:0; font-size: 1.2rem;">Live AQI & Trends</h3>
        <p style="color:{subtext}; font-size: 0.85rem; margin-top: 10px;">Monitor real-time air quality and historical patterns for any city.</p>
    </div>
    <div class="feature-card">
        <div class="emoji">🔮</div>
        <h3 style="color:{accent}; margin:0; font-size: 1.2rem;">28-Day Forecast</h3>
        <p style="color:{subtext}; font-size: 0.85rem; margin-top: 10px;">Advanced AI models predicting pollution levels for the next month.</p>
    </div>
    <div class="feature-card">
        <div class="emoji">💚</div>
        <h3 style="color:{accent}; margin:0; font-size: 1.2rem;">Health Advisory</h3>
        <p style="color:{subtext}; font-size: 0.85rem; margin-top: 10px;">Personalized health safety protocols based on current air data.</p>
    </div>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown(f"<h2 style='font-family:Orbitron; color:{text}; margin-bottom:0;'>AtmosIQ</h2>", unsafe_allow_html=True)
    st.write("---")
    st.page_link("app.py", label="🏠 Home", icon="🏠")
    st.page_link("pages/1_Live_AQI_Trends.py", label="📍 Live AQI & Trends", icon="📍")
    st.page_link("pages/3_28_Day_Predictions.py", label="🔮 28-Day Forecast", icon="🔮")
    st.page_link("pages/4_Health_Advice.py", label="💚 Health Advisory", icon="💚")
    st.page_link("pages/0_About.py", label="ℹ️ About", icon="ℹ️")
    st.sidebar.markdown("<br><br><br>", unsafe_allow_html=True)
    st.sidebar.info("Tip: You can switch between features anytime using this sidebar menu.")