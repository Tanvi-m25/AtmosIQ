import streamlit as st
st.set_page_config(page_title="About AtmosIQ", page_icon="ℹ️", layout="wide")
bg = "#0a0e1a"
card_bg = "#151b2e"
text = "#e2e8f0"
subtext = "#94a3b8"
accent = "#6366f1"
border = "rgba(148, 163, 184, 0.1)"
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600;700;800&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&display=swap');
.stApp {{
    background: {bg};
    color: {text};
    font-family: 'Poppins', sans-serif;
}}
#MainMenu, footer, header {{ visibility: hidden; }}
[data-testid="stSidebar"] {{
    background: {card_bg};
    border-right: 1px solid {border};
    font-family: 'Poppins', sans-serif;
}}
[data-testid="stMarkdownContainer"] h1 {{
    font-family: 'Orbitron', sans-serif !important;
    letter-spacing: 1px;
}}
h2, h3 {{
    font-family: 'Poppins', sans-serif;
    letter-spacing: 1px;
}}
.section {{
    background: {card_bg};
    border-radius: 16px;
    padding: 2rem;
    margin: 1.5rem 0;
    border: 1px solid {border};
}}
.stButton > button {{
    background: linear-gradient(135deg, {accent}, #4f46e5) !important;
    color: white !important;
    border: none !important;
    padding: 0.8rem 2rem !important;
    font-weight: 700 !important;
    border-radius: 12px !important;
}}
</style>
""", unsafe_allow_html=True)
st.title("ℹ️ About AtmosIQ")
st.markdown("""
<div class="section">
<h2>🌍 The Air Quality Crisis in India</h2>
<p>India faces one of the world's most severe air pollution challenges, with over 1.2 million deaths annually linked to air pollution. Many citizens still lack access to timely and understandable air quality information.</p>
<p>AtmosIQ was created to bridge this gap and empower citizens with reliable environmental intelligence.</p>
</div>
<div class="section">
<h2>🎯 Our Mission</h2>
<p>AtmosIQ empowers citizens to make informed decisions by providing real-time air quality data, 28-day forecasts, and health recommendations.</p>
<ul>
<li>Monitor real-time AQI</li>
<li>Predict pollution trends</li>
<li>Understand health risks</li>
<li>Make safer lifestyle choices</li>
</ul>
</div>
""", unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    <div class="section" style="height: 100%;">
    <h2>👥 Our Vision</h2>
    <p>We envision a future where every citizen can access reliable environmental data to protect their health.</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="section" style="height: 100%;">
    <h2>📬 Join Our Mission</h2>
    <ul>
    <li>Share feedback & Contribute code</li>
    <li>Spread awareness</li>
    <li>Support clean air initiatives</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
st.markdown("""
<div class="section" style="text-align:center;">
<h2>🌫️ Together, We Can Create a Healthier Future</h2>
<p><strong>AtmosIQ — Intelligence for the air you breathe</strong></p>
</div>
""", unsafe_allow_html=True)
st.markdown("---")
if st.button("📩 Contact the Team"):
    st.markdown(f"""
    <div style="background: {card_bg}; padding: 1.5rem; border-radius: 12px; border: 1px solid {border}; margin-top: 10px;">
    <h3>Contact AtmosIQ Team</h3>
    <p>You can reach us at: <br>
    <a href="mailto:atmosteam@example.com" style="color: {accent}; font-weight: 600;">atmosteam@example.com</a></p>
    </div>
    """, unsafe_allow_html=True)