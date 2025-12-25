import streamlit as st

st.set_page_config(page_title="AtmosIQ", page_icon="🌫️", layout="wide")

# Initialize session state
if "started" not in st.session_state:
    st.session_state.started = False

# Premium color scheme (fixed for all)
bg = "#0a0e1a"
card_bg = "#151b2e"
text = "#e2e8f0"
subtext = "#94a3b8"
accent = "#6366f1"
accent_hover = "#4f46e5"
border = "rgba(148, 163, 184, 0.1)"
shadow = "rgba(0, 0, 0, 0.3)"

st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800;900&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800;900&display=swap');
    
    * {{
        font-family: 'Poppins', sans-serif;
        margin: 0;
        padding: 0;
    }}
    
    .stApp {{
        background: {bg};
        color: {text};
    }}
    
    /* Hide Streamlit elements */
    #MainMenu, footer, header {{visibility: hidden;}}
    section[data-testid="stSidebarNav"] {{display: none !important;}}
    
    /* Hide sidebar on landing */
    [data-testid="stSidebar"] {{
        display: {'none' if not st.session_state.started else 'block'};
        background: {card_bg};
        border-right: 1px solid {border};
    }}
    
    /* Landing hero section */
    .hero {{
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        min-height: 70vh;
        text-align: center;
        padding: 3rem 2rem;
        position: relative;
    }}
    
    /* Animated background gradient */
    .hero::before {{
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, {accent}08 0%, transparent 70%);
        animation: pulse 8s ease-in-out infinite;
        z-index: 0;
    }}
    
    @keyframes pulse {{
        0%, 100% {{ transform: scale(1); opacity: 0.5; }}
        50% {{ transform: scale(1.1); opacity: 0.8; }}
    }}
    
    .hero-content {{
        position: relative;
        z-index: 1;
    }}
    
    .hero-badge {{
        display: inline-block;
        padding: 0.75rem 2rem;
        background: linear-gradient(135deg, {accent}20, {accent_hover}15);
        border: 1px solid {accent}40;
        border-radius: 50px;
        color: {accent};
        font-size: 0.95rem;
        font-weight: 600;
        margin-bottom: 2.5rem;
        letter-spacing: 0.5px;
        box-shadow: 0 4px 20px {accent}20;
        animation: fadeInUp 0.8s ease;
    }}
    
    .hero h1 {{
        font-family: 'Orbitron', sans-serif !important;
        font-size: 6rem;
        font-weight: 900;
        margin: 0;
        line-height: 1.1;
        background: linear-gradient(135deg, {accent}, {accent_hover}, #8b5cf6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1.5rem;
        animation: fadeInUp 0.8s ease 0.2s both;
        letter-spacing: 2px;
    }}
    
    .hero-tagline {{
        font-size: 1.8rem;
        color: {subtext};
        margin-bottom: 1rem;
        font-weight: 300;
        font-style: italic;
        animation: fadeInUp 0.8s ease 0.4s both;
    }}
    
    .hero-subtitle {{
        font-size: 1.3rem;
        color: {subtext};
        margin-bottom: 3rem;
        max-width: 700px;
        line-height: 1.7;
        animation: fadeInUp 0.8s ease 0.6s both;
    }}
    
    @keyframes fadeInUp {{
        from {{
            opacity: 0;
            transform: translateY(30px);
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}
    
    /* CTA Button */
    .cta-button {{
        animation: fadeInUp 0.8s ease 0.8s both;
    }}
    
    .stButton > button {{
        background: linear-gradient(135deg, {accent}, {accent_hover}) !important;
        color: white !important;
        border: none !important;
        padding: 1.2rem 3rem !important;
        font-size: 1.2rem !important;
        font-weight: 700 !important;
        border-radius: 50px !important;
        box-shadow: 0 10px 40px {accent}50 !important;
        transition: all 0.4s ease !important;
        letter-spacing: 0.5px;
    }}
    
    .stButton > button:hover {{
        transform: translateY(-3px) scale(1.05) !important;
        box-shadow: 0 15px 60px {accent}70 !important;
    }}
    
    /* Feature cards grid */
    .features {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
        gap: 2rem;
        margin-top: 6rem;
        padding: 0 2rem 4rem 2rem;
        max-width: 1400px;
        margin-left: auto;
        margin-right: auto;
    }}
    
    .feature-card {{
        background: {card_bg};
        border: 1px solid {border};
        border-radius: 20px;
        padding: 2.5rem;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
        box-shadow: 0 4px 20px {shadow};
    }}
    
    .feature-card::before {{
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(135deg, {accent}05, transparent);
        opacity: 0;
        transition: opacity 0.4s ease;
    }}
    
    .feature-card:hover {{
        transform: translateY(-10px) scale(1.02);
        box-shadow: 0 20px 60px {shadow}, 0 0 0 1px {accent}30;
        border-color: {accent}50;
    }}
    
    .feature-card:hover::before {{
        opacity: 1;
    }}
    
    .feature-icon {{
        font-size: 3.5rem;
        margin-bottom: 1.5rem;
        display: inline-block;
        transition: transform 0.4s ease;
    }}
    
    .feature-card:hover .feature-icon {{
        transform: scale(1.2) rotate(5deg);
    }}
    
    .feature-title {{
        font-size: 1.4rem;
        font-weight: 700;
        color: {text};
        margin-bottom: 1rem;
        letter-spacing: -0.5px;
    }}
    
    .feature-desc {{
        color: {subtext};
        line-height: 1.7;
        font-size: 1rem;
    }}
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {{
        padding-top: 2rem;
    }}
    
    [data-testid="stSidebar"] h2 {{
        font-family: 'Orbitron', sans-serif !important;
        font-weight: 800;
        font-size: 1.8rem;
        padding: 1rem 1.5rem;
        margin: 0 0 2rem 0;
        color: {text};
    }}
    
    /* Info box */
    .element-container .stAlert {{
        background: {card_bg} !important;
        border: 1px solid {border} !important;
        border-left: 4px solid {accent} !important;
        color: {text} !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        box-shadow: 0 4px 15px {shadow} !important;
    }}
    
    /* Responsive */
    @media (max-width: 768px) {{
        .hero h1 {{
            font-size: 3.5rem;
        }}
        .hero-tagline {{
            font-size: 1.3rem;
        }}
        .hero-subtitle {{
            font-size: 1.1rem;
        }}
        .features {{
            grid-template-columns: 1fr;
            gap: 1.5rem;
        }}
    }}
</style>
""", unsafe_allow_html=True)

# Landing Page
if not st.session_state.started:
    st.markdown(f"""
    <div class="hero">
        <div class="hero-content">
            <div class="hero-badge">🌫️ AI-Powered Air Quality Intelligence</div>
            <h1>AtmosIQ</h1>
            <p class="hero-tagline">"Intelligence for the air you breathe."</p>
            <p class="hero-subtitle">
                Real-time air quality monitoring and 28-day AI forecasting 
                to help you breathe safer, plan smarter
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([2, 2, 2])
    with col2:
        st.markdown('<div class="cta-button">', unsafe_allow_html=True)
        if st.button("Get Started →", use_container_width=True, key="cta"):
            st.session_state.started = True
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="features">
        <div class="feature-card">
            <div class="feature-icon">📍</div>
            <div class="feature-title">Live AQI Tracking</div>
            <div class="feature-desc">Monitor real-time air quality for any Indian city with instant health advisories</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🔮</div>
            <div class="feature-title">AI Predictions</div>
            <div class="feature-desc">28-day pollution forecasts using advanced machine learning models</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <div class="feature-title">Trend Analysis</div>
            <div class="feature-desc">Historical data visualization to understand pollution patterns</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">💚</div>
            <div class="feature-title">Health Guidance</div>
            <div class="feature-desc">Personalized recommendations based on current air quality levels</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Main App (after Get Started)
else:
    st.sidebar.markdown("## 🌫️ AtmosIQ")
    st.sidebar.page_link("pages/1_Live_AQI_Trends.py", label="📍 Live AQI & Trends")
    st.sidebar.page_link("pages/3_28_Day_Predictions.py", label="🔮 28-Day Forecast")
    st.sidebar.page_link("pages/4_Health_Advice.py", label="💚 Health Advisory")
    st.sidebar.page_link("pages/0_About.py", label="ℹ️ About")
    
    st.info("👈 Select a page from the sidebar to explore AtmosIQ features")