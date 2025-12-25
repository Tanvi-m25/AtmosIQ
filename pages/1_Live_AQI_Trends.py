import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
st.set_page_config(page_title="Live AQI", page_icon="📍", layout="wide")
bg = "#0a0e1a"
card_bg = "#151b2e"
text = "#e2e8f0"
subtext = "#94a3b8"
accent = "#6366f1"
border = "rgba(148, 163, 184, 0.1)"
shadow = "rgba(0, 0, 0, 0.3)"
input_bg = "#1e293b"
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800;900&display=swap');
    * {{ font-family: 'Poppins', sans-serif; }}
    .stApp {{ background: {bg}; color: {text}; }}
    #MainMenu, footer, header {{visibility: hidden;}}
    [data-testid="stSidebar"] {{ background: {card_bg}; border-right: 1px solid {border}; }}
    [data-testid="stSidebar"] h2 {{ font-family: 'Orbitron', sans-serif !important; }}
    h1 {{ font-family: 'Orbitron', sans-serif !important; color: {text}; font-weight: 800; font-size: 2.5rem; margin-bottom: 0.5rem; letter-spacing: 1px; }}
    .subtitle {{ color: {subtext}; font-size: 1.1rem; margin-bottom: 2rem; }}
    .stTextInput > div > div > input {{ background: {input_bg} !important; color: {text} !important; border: 1px solid {border} !important; border-radius: 12px !important; padding: 1rem !important; }}
    .stSelectbox > div > div {{ background: {input_bg} !important; border: 1px solid {border} !important; border-radius: 12px !important; color: {text} !important; }}
    .metric-card {{ background: {card_bg}; padding: 2rem; border-radius: 16px; border: 1px solid {border}; text-align: center; box-shadow: 0 4px 20px {shadow}; transition: all 0.3s ease; position: relative; overflow: hidden; }}
    .metric-value {{ font-size: 3rem; font-weight: 800; margin: 0; position: relative; z-index: 1; }}
    .metric-label {{ font-size: 0.9rem; color: {subtext}; text-transform: uppercase; letter-spacing: 1px; margin-top: 0.5rem; font-weight: 600; position: relative; z-index: 1; }}
    .stSuccess, .stInfo, .stWarning, .stError {{ background: {card_bg} !important; border: 1px solid {border} !important; border-radius: 12px !important; padding: 1.5rem !important; color: {text} !important; box-shadow: 0 4px 15px {shadow} !important; }}
    .stSuccess {{ border-left: 4px solid #10b981 !important; }}
    .stInfo {{ border-left: 4px solid #3b82f6 !important; }}
    .stWarning {{ border-left: 4px solid #f59e0b !important; }}
    .stError {{ border-left: 4px solid #ef4444 !important; }}
    h3 {{ color: {text}; font-weight: 700; margin-top: 2rem; margin-bottom: 1rem; }}
</style>
""", unsafe_allow_html=True)
st.title("📍 Live AQI & Trends")
st.markdown(f'<p class="subtitle">Monitor real-time air quality for any Indian city</p>', unsafe_allow_html=True)
WAQI_TOKEN = "d0f5a5fd1e2b68ae4db8aa8ed7a60f46142fa1a8"
INDIAN_CITIES = ["Delhi", "Mumbai", "Bangalore", "Kolkata", "Chennai", "Hyderabad", "Pune", "Ahmedabad", "Jaipur", "Lucknow", "Kanpur", "Nagpur", "Indore", "Patna", "Bhopal", "Ludhiana", "Agra", "Nashik", "Vadodara", "Rajkot", "Varanasi", "Srinagar", "Amritsar", "Chandigarh", "Guwahati", "Shimla", "Dehradun", "Ranchi", "Raipur", "Bhubaneswar", "Coimbatore", "Kochi", "Thiruvananthapuram", "Visakhapatnam", "Vijayawada", "Madurai", "Mysore", "Gurgaon", "Noida", "Faridabad", "Ghaziabad", "Meerut", "Allahabad", "Jabalpur", "Jodhpur"]
col1, col2 = st.columns([1, 1])
with col1:
    selected_city = st.selectbox("🔍 Select City from Dropdown", [""] + INDIAN_CITIES, index=0)
with col2:
    typed_city = st.text_input("✍️ Or Type City Name", placeholder="e.g., Delhi, Mumbai...")
city = typed_city if typed_city else selected_city
def get_aqi_real_time(city_name):
    try:
        city_clean = city_name.strip().lower()
        city_variations = [city_clean, f"{city_clean}, india", city_clean.replace(" ", "-")]
        for variation in city_variations:
            try:
                url = f"https://api.waqi.info/feed/{variation}/?token={WAQI_TOKEN}"
                response = requests.get(url, timeout=8)
                data = response.json()
                if data.get("status") == "ok": return data["data"]
            except: continue
    except: pass
    return None
def get_aqi_category(aqi):
    try:
        aqi = int(aqi)
        if aqi <= 50: return "Good", "#10b981"
        elif aqi <= 100: return "Moderate", "#f59e0b"
        elif aqi <= 200: return "Unhealthy", "#ef4444"
        elif aqi <= 300: return "Very Unhealthy", "#dc2626"
        else: return "Hazardous", "#991b1b"
    except: return "Unknown", "#64748b"
if city:
    with st.spinner(f"🔄 Fetching data for {city}..."):
        data = get_aqi_real_time(city)
    if data:
        aqi = data.get("aqi")
        if aqi and aqi != "-":
            try:
                aqi = int(float(aqi))
                category, color = get_aqi_category(aqi)
                iaqi = data.get("iaqi", {})
                pm25_val = iaqi.get("pm25", {}).get("v", "N/A")
                temp_val = iaqi.get("t", {}).get("v", "N/A")
                hum_val = iaqi.get("h", {}).get("v", "N/A")
                st.info(f"📍 Station: {data.get('city', {}).get('name', city)} | ⏰ Updated: {data.get('time', {}).get('s', 'N/A')}")
                m_col1, m_col2, m_col3, m_col4 = st.columns(4)
                with m_col1: st.markdown(f'<div class="metric-card"><div class="metric-value" style="color: {color};">{aqi}</div><div class="metric-label">AQI</div></div>', unsafe_allow_html=True)
                with m_col2: st.markdown(f'<div class="metric-card"><div class="metric-value" style="color: {color}; font-size: 1.8rem;">{category}</div><div class="metric-label">Status</div></div>', unsafe_allow_html=True)
                with m_col3: st.markdown(f'<div class="metric-card"><div class="metric-value" style="font-size: 2.5rem; color: {accent};">{pm25_val}</div><div class="metric-label">PM2.5</div></div>', unsafe_allow_html=True)
                with m_col4:
                    val = f"{temp_val}°C" if temp_val != "N/A" else f"{hum_val}%"
                    lbl = "Temperature" if temp_val != "N/A" else "Humidity"
                    st.markdown(f'<div class="metric-card"><div class="metric-value" style="font-size: 2.5rem; color: {accent};">{val}</div><div class="metric-label">{lbl}</div></div>', unsafe_allow_html=True)
                st.markdown("### 💡 Health Advisory")
                if aqi <= 50: st.success("🟢 Good — Air quality is satisfactory.")
                elif aqi <= 100: st.info("🟡 Moderate — Acceptable quality.")
                elif aqi <= 200: st.warning("🟠 Unhealthy for Sensitive Groups — Reduce outdoor exertion.")
                else: st.error("🔴 Unhealthy / Hazardous — Avoid outdoor activities.")
                forecast = data.get("forecast", {}).get("daily", {}).get("pm25", [])
                if forecast:
                    st.markdown("### 📊 7-Day PM2.5 Forecast")
                    df = pd.DataFrame(forecast)
                    fig = go.Figure(go.Scatter(x=df["day"], y=df["avg"], mode='lines+markers', line=dict(color=accent, width=3), fill='tozeroy', fillcolor=f'rgba(99, 102, 241, 0.15)'))
                    fig.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', height=350, margin=dict(l=0,r=0,t=30,b=0))
                    st.plotly_chart(fig, use_container_width=True)
            except: st.warning("Data parsing error.")
    else: st.warning(f"⚠️ Unable to retrieve data for **{city}**.")
else: st.info("👆 Select or type a city name to get real-time air quality data")
st.markdown("---")
if st.button("🔍 Click here to know about live monitoring"):
    st.markdown(f"""
    <div style="background: {card_bg}; padding: 2rem; border-radius: 12px; border: 1px solid {border}; box-shadow: 0 4px 15px {shadow};">
        <h4 style="color: {accent};">Powered by Global Monitoring Network</h4>
        <p style="color: {text}; line-height: 1.8;">AtmosIQ aggregates real-time air quality data from thousands of monitoring stations across India and worldwide.</p>
        <p style="color: {subtext}; margin-top: 1rem;">📡 Data updates hourly | 🌍 Covers 45+ Indian cities | ✅ WHO-standard measurements | 🔬 Professional-grade sensors</p>
    </div>
    """, unsafe_allow_html=True)