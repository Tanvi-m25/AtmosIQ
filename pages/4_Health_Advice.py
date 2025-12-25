import streamlit as st
st.set_page_config(page_title="Health Advisory", page_icon="💚", layout="wide")
bg = "#0a0e1a"
card_bg = "#151b2e"
text = "#e2e8f0"
subtext = "#94a3b8"
accent = "#6366f1"
border = "rgba(148, 163, 184, 0.1)"
shadow = "rgba(0, 0, 0, 0.3)"
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800;900&display=swap');
    
    * {{
        font-family: 'Poppins', sans-serif;
    }}
    .stApp {{
        background: {bg};
        color: {text};
    }}
    #MainMenu, footer, header {{visibility: hidden;}}
    [data-testid="stSidebar"] {{
        background: {card_bg};
        border-right: 1px solid {border};
    }}   
    [data-testid="stSidebar"] h2 {{
        font-family: 'Orbitron', sans-serif !important;
    }}  
    h1 {{
        font-family: 'Orbitron', sans-serif !important;
        color: {text};
        font-weight: 800;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        letter-spacing: 1px;
    }}
    .subtitle {{
        color: {subtext};
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }} 
    h2, h3 {{
        color: {text};
        font-weight: 700;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }}
    /* Slider styling */
    .stSlider > div > div > div {{
        background: {accent} !important;
    }}
    /* Category display box */
    .category-box {{
        background: {card_bg};
        padding: 2rem;
        border-radius: 16px;
        text-align: center;
        border: 1px solid {border};
        box-shadow: 0 8px 30px {shadow};
        margin-bottom: 2rem;
    }}
    .category-value {{
        font-size: 4rem;
        font-weight: 900;
        margin-bottom: 0.5rem;
    }}
    .category-label {{
        font-size: 1.8rem;
        font-weight: 700;
        margin-top: 0.5rem;
    }}
    /* Recommendations box */
    .recommendations {{
        background: {card_bg};
        padding: 2rem;
        border-radius: 16px;
        border: 1px solid {border};
        box-shadow: 0 4px 20px {shadow};
        line-height: 1.8;
    }}
    .recommendations h4 {{
        color: {accent};
        margin-top: 0;
        margin-bottom: 1rem;
        font-size: 1.3rem;
    }}
    .recommendations ul {{
        margin-left: 1.5rem;
        color: {text};
    }}
    .recommendations li {{
        margin-bottom: 0.8rem;
        font-size: 1.05rem;
    }}
    /* Info cards */
    .info-card {{
        background: {card_bg};
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid {border};
        box-shadow: 0 4px 15px {shadow};
        margin-bottom: 1rem;
        transition: all 0.3s ease;
    }}
    .info-card:hover {{
        transform: translateY(-3px);
        box-shadow: 0 8px 25px {shadow};
        border-color: {accent}30;
    }}
    .info-card h4 {{
        color: {accent};
        margin-top: 0;
        margin-bottom: 0.8rem;
        font-size: 1.2rem;
        font-weight: 700;
    }}
    .info-card p {{
        color: {subtext};
        line-height: 1.7;
        margin: 0;
    }}
    /* AQI scale table */
    .aqi-scale {{
        background: {card_bg};
        border-radius: 12px;
        overflow: hidden;
        border: 1px solid {border};
        box-shadow: 0 4px 20px {shadow};
    }}
    .aqi-row {{
        display: grid;
        grid-template-columns: 1fr 2fr 3fr;
        padding: 1rem 1.5rem;
        border-bottom: 1px solid {border};
        gap: 1rem;
    }}
    .aqi-row:last-child {{
        border-bottom: none;
    }}
    .aqi-row:hover {{
        background: {accent}10;
    }}
    .aqi-range {{
        font-weight: 700;
        font-size: 1.1rem;
    }}
    .aqi-category {{
        font-weight: 600;
        font-size: 1.05rem;
    }}
    .aqi-description {{
        color: {subtext};
        font-size: 0.95rem;
    }}
    /* Alert boxes */
    .stSuccess, .stInfo, .stWarning, .stError {{
        background: {card_bg} !important;
        border: 1px solid {border} !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        color: {text} !important;
        box-shadow: 0 4px 15px {shadow} !important;
    }}
</style>
""", unsafe_allow_html=True)
st.title("💚 Health Advisory")
st.markdown(f'<p class="subtitle">Get personalized recommendations based on air quality levels</p>', unsafe_allow_html=True)
st.markdown("### 🎚️ Simulate AQI Level")
aqi = st.slider("Move the slider to see health advice for different AQI levels", 0, 500, 100, help="Slide to simulate different air quality conditions")
col1, col2 = st.columns([1, 2])

with col1:
    if aqi <= 50:
        color = "#10b981"
        category = "Good"
        emoji = "🟢"
    elif aqi <= 100:
        color = "#f59e0b"
        category = "Moderate"
        emoji = "🟡"
    elif aqi <= 200:
        color = "#ef4444"
        category = "Unhealthy"
        emoji = "🟠"
    elif aqi <= 300:
        color = "#dc2626"
        category = "Very Unhealthy"
        emoji = "🔴"
    else:
        color = "#991b1b"
        category = "Hazardous"
        emoji = "🟣"
    
    st.markdown(f"""
    <div class="category-box" style="border-left: 6px solid {color};">
        <div class="category-value" style="color: {color};">{aqi}</div>
        <div class="category-label" style="color: {color};">{emoji} {category}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown('<div class="recommendations">', unsafe_allow_html=True)
    
    if aqi <= 50:
        st.markdown("""
        <h4>✅ Excellent Air Quality!</h4>
        <ul>
            <li><strong>Outdoor Activities:</strong> Perfect day for all outdoor activities, sports, and exercise</li>
            <li><strong>Ventilation:</strong> Open windows to let fresh air circulate indoors</li>
            <li><strong>Exercise:</strong> Ideal conditions for running, cycling, and other cardio activities</li>
            <li><strong>Children & Elderly:</strong> No restrictions on outdoor play and activities</li>
        </ul>
        """, unsafe_allow_html=True)
    elif aqi <= 100:
        st.markdown("""
        <h4>⚠️ Acceptable Air Quality</h4>
        <ul>
            <li><strong>General Public:</strong> Air quality is acceptable for most people</li>
            <li><strong>Sensitive Groups:</strong> Individuals with respiratory conditions should limit prolonged outdoor exertion</li>
            <li><strong>Exercise:</strong> Moderate outdoor exercise is fine, but monitor for any symptoms</li>
            <li><strong>Precautions:</strong> Consider reducing intensity of outdoor workouts if you have asthma or heart disease</li>
        </ul>
        """, unsafe_allow_html=True)
    elif aqi <= 200:
        st.markdown("""
        <h4>🚨 Unhealthy for Sensitive Groups</h4>
        <ul>
            <li><strong>Sensitive Groups:</strong> Children, elderly, pregnant women, and people with respiratory/heart conditions should minimize outdoor exposure</li>
            <li><strong>Masks:</strong> Wear N95 or KN95 masks when going outside</li>
            <li><strong>Indoor Activities:</strong> Prefer indoor exercises and activities</li>
            <li><strong>Air Purifiers:</strong> Use indoor air purifiers and keep windows closed</li>
            <li><strong>Medication:</strong> Keep rescue inhalers and medications readily available</li>
        </ul>
        """, unsafe_allow_html=True)
    elif aqi <= 300:
        st.markdown("""
        <h4>⛔ Unhealthy for Everyone</h4>
        <ul>
            <li><strong>Stay Indoors:</strong> Everyone should avoid prolonged outdoor exposure</li>
            <li><strong>Masks Mandatory:</strong> Wear N95/KN95 masks if you must go outside</li>
            <li><strong>Cancel Events:</strong> Postpone outdoor activities, sports events, and gatherings</li>
            <li><strong>Air Purifiers:</strong> Run air purifiers continuously indoors</li>
            <li><strong>Seal Spaces:</strong> Keep windows and doors closed, use weather stripping if needed</li>
            <li><strong>Health Monitoring:</strong> Watch for symptoms like coughing, shortness of breath, chest pain</li>
        </ul>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <h4>🆘 Health Emergency - Hazardous Conditions</h4>
        <ul>
            <li><strong>Do NOT Go Outside:</strong> Avoid all outdoor activities without exception</li>
            <li><strong>Seal Your Home:</strong> Close all windows and doors, seal gaps with tape if necessary</li>
            <li><strong>Air Purifiers:</strong> Run on maximum setting 24/7</li>
            <li><strong>Medical Alert:</strong> Seek medical attention immediately if experiencing breathing difficulties, chest pain, or severe symptoms</li>
            <li><strong>Emergency Kit:</strong> Have medications, masks, and emergency contacts ready</li>
            <li><strong>Evacuation:</strong> Consider temporarily relocating if conditions persist</li>
        </ul>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("## 📚 Understanding Air Quality")

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
    <div class="info-card">
        <h4>🏃 Exercise Guidelines</h4>
        <p>
            <strong>AQI 0-50:</strong> All activities safe<br>
            <strong>AQI 51-100:</strong> Sensitive groups should reduce prolonged exertion<br>
            <strong>AQI 101-150:</strong> Reduce outdoor exercise intensity<br>
            <strong>AQI 151+:</strong> Move workouts indoors
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="info-card">
        <h4>🏠 Indoor Air Quality</h4>
        <p>
            • Use HEPA air purifiers (remove 99.97% of particles)<br>
            • Maintain humidity between 30-50%<br>
            • Avoid smoking, incense, and candles<br>
            • Clean AC filters regularly<br>
            • Use exhaust fans while cooking
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="info-card">
        <h4>🥗 Diet & Immunity</h4>
        <p>
            • Antioxidant-rich foods (berries, green tea)<br>
            • Vitamin C sources (citrus fruits, peppers)<br>
            • Omega-3 fatty acids (fish, flaxseeds)<br>
            • Stay hydrated (8-10 glasses water/day)<br>
            • Reduce processed and fried foods
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="info-card">
        <h4>⚠️ Warning Signs</h4>
        <p>
            Seek medical help if you experience:<br>
            • Persistent cough or wheezing<br>
            • Shortness of breath at rest<br>
            • Chest pain or tightness<br>
            • Irregular heartbeat<br>
            • Severe headache or dizziness
        </p>
    </div>
    """, unsafe_allow_html=True)
st.markdown("---")
st.markdown("## 📊 Complete AQI Scale Reference")
st.markdown(f"""
<div class="aqi-scale">
    <div class="aqi-row" style="background: {accent}20;">
        <div style="color: {accent}; font-weight: 800;">AQI Range</div>
        <div style="color: {accent}; font-weight: 800;">Category</div>
        <div style="color: {accent}; font-weight: 800;">Health Impact</div>
    </div>
    <div class="aqi-row">
        <div class="aqi-range" style="color: #10b981;">0 - 50</div>
        <div class="aqi-category" style="color: #10b981;">🟢 Good</div>
        <div class="aqi-description">Air quality is satisfactory, and air pollution poses little or no risk</div>
    </div>
    <div class="aqi-row">
        <div class="aqi-range" style="color: #f59e0b;">51 - 100</div>
        <div class="aqi-category" style="color: #f59e0b;">🟡 Moderate</div>
        <div class="aqi-description">Acceptable quality. Unusually sensitive people should consider limiting prolonged outdoor exertion</div>
    </div>
    <div class="aqi-row">
        <div class="aqi-range" style="color: #ef4444;">101 - 200</div>
        <div class="aqi-category" style="color: #ef4444;">🟠 Unhealthy for Sensitive Groups</div>
        <div class="aqi-description">Sensitive groups (children, elderly, respiratory patients) may experience health effects</div>
    </div>
    <div class="aqi-row">
        <div class="aqi-range" style="color: #dc2626;">201 - 300</div>
        <div class="aqi-category" style="color: #dc2626;">🔴 Unhealthy</div>
        <div class="aqi-description">Everyone may begin to experience health effects; sensitive groups may have more serious effects</div>
    </div>
    <div class="aqi-row">
        <div class="aqi-range" style="color: #991b1b;">301 - 500</div>
        <div class="aqi-category" style="color: #991b1b;">🟣 Hazardous</div>
        <div class="aqi-description">Health alert: everyone may experience serious health effects. Emergency conditions</div>
    </div>
</div>
""", unsafe_allow_html=True)
st.markdown("---")
st.markdown("## 💡 General Health Tips")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="info-card">
        <h4>🌡️ Daily Monitoring</h4>
        <p>
            • Check AQI every morning<br>
            • Plan activities accordingly<br>
            • Set AQI alerts on phone<br>
            • Track symptom patterns
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="info-card">
        <h4>😷 Protective Equipment</h4>
        <p>
            • N95/KN95 masks (replace every 40 hrs)<br>
            • Fit properly over nose & mouth<br>
            • Don't reuse disposable masks<br>
            • Store in clean, dry place
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="info-card">
        <h4>🏥 Medical Preparation</h4>
        <p>
            • Keep prescriptions updated<br>
            • Have spare inhalers<br>
            • Know emergency contacts<br>
            • Regular health check-ups
        </p>
    </div>
    """, unsafe_allow_html=True)