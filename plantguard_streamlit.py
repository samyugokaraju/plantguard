import streamlit as st
import time

# ── Page config ──────────────────────────────────────────────
st.set_page_config(
    page_title="PlantGuard",
    page_icon="🌱",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&display=swap');

  html, body, [class*="css"] {
    font-family: 'Share Tech Mono', monospace;
    background-color: #0a0f1e;
    color: #cce8ff;
  }

  /* header banner */
  .pg-header {
    background: linear-gradient(135deg, #061428, #0d1f3c);
    border: 2px solid #00e5ff;
    border-radius: 12px;
    padding: 28px;
    text-align: center;
    margin-bottom: 24px;
  }
  .pg-header h1 { color: #00e5ff; font-size: 2.2rem; letter-spacing: 6px; margin: 0; }
  .pg-header p  { color: #5a8aaa; font-size: 0.85rem; letter-spacing: 3px; margin-top: 6px; }

  /* metric cards */
  div[data-testid="metric-container"] {
    background: #0d1a2e;
    border: 1px solid #1a3a5c;
    border-radius: 10px;
    padding: 14px 18px;
  }
  div[data-testid="metric-container"] label { color: #5a8aaa !important; font-size: 0.75rem; letter-spacing: 2px; }
  div[data-testid="metric-container"] [data-testid="stMetricValue"] { color: #00e5ff; font-size: 1.6rem; }

  /* section titles */
  .section-title {
    color: #00e5ff;
    font-size: 0.75rem;
    letter-spacing: 4px;
    text-transform: uppercase;
    border-bottom: 1px solid #1a3a5c;
    padding-bottom: 6px;
    margin: 20px 0 14px;
  }

  /* insight box */
  .insight-box {
    background: #0d1a2e;
    border-left: 3px solid #00e5ff;
    border-radius: 0 8px 8px 0;
    padding: 10px 16px;
    margin-bottom: 8px;
    font-size: 0.85rem;
    color: #cce8ff;
  }

  /* fix item */
  .fix-item {
    background: #0d1a2e;
    border-left: 4px solid #ffeb3b;
    border-radius: 0 8px 8px 0;
    padding: 12px 18px;
    margin-bottom: 10px;
  }
  .fix-item.critical { border-color: #ff5252; }
  .fix-item h4 { margin: 0 0 4px; font-size: 0.95rem; color: #ffeb3b; }
  .fix-item.critical h4 { color: #ff5252; }
  .fix-item p  { margin: 0; font-size: 0.8rem; color: #5a8aaa; }
  .fix-item p span { color: #cce8ff; }

  /* footer */
  .pg-footer {
    background: #061820;
    border: 1px solid #00e676;
    border-radius: 8px;
    padding: 14px 22px;
    color: #00e676;
    font-size: 0.8rem;
    letter-spacing: 3px;
    text-align: center;
    margin-top: 28px;
  }

  /* hide streamlit branding */
  #MainMenu, footer { visibility: hidden; }
  .block-container { padding-top: 2rem; }

  /* analyse button */
  div.stButton > button {
    background: transparent;
    border: 2px solid #00e5ff;
    color: #00e5ff;
    font-family: 'Share Tech Mono', monospace;
    font-size: 1rem;
    letter-spacing: 4px;
    padding: 14px 40px;
    border-radius: 8px;
    width: 100%;
    transition: background 0.2s;
    cursor: pointer;
  }
  div.stButton > button:hover {
    background: rgba(0,229,255,0.1);
    border-color: #00e5ff;
    color: #00e5ff;
  }
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────
st.markdown("""
<div class="pg-header">
  <h1>🌱 PLANTGUARD</h1>
  <p>Real-Time Plant Health Monitor · Demo Mode</p>
</div>
""", unsafe_allow_html=True)

# ── Sample data (mimics real sensor output) ───────────────────
SENSOR_DATA = {
    "temp":     22.6,
    "humidity": 45.0,
    "light":    312.0,
    "soil":     6.56,
    "ph":       2.26,
}

CAMERA_NOTE = "Plant looks healthy. Leaves are green and vibrant. Continue current care routine."

ISSUES = [
    {
        "priority": 2,
        "label":    "Soil too dry (6.56%)",
        "effect":   "Roots lack water, plant may wilt",
        "fix":      "Water thoroughly until soil is evenly moist",
        "critical": False,
    },
    {
        "priority": 5,
        "label":    "Soil too acidic (pH 2.26)",
        "effect":   "Limits nutrient absorption",
        "fix":      "Add small amount of lime to raise pH",
        "critical": True,
    },
]

INSIGHTS = [
    "Camera shows healthy green colour — visual health confirmed.",
    "Low soil moisture detected. Recommend watering soon to prevent wilting.",
    "Critically low pH (2.26) — nutrient uptake is severely impaired. Add lime or buffer solution.",
    "Temperature (22.6°C) and humidity (45%) are within optimal range.",
]

# ── Analyse button ────────────────────────────────────────────
col_l, col_c, col_r = st.columns([1, 2, 1])
with col_c:
    analyse = st.button("⟳  ANALYSE PLANT")

if not analyse:
    st.markdown(
        "<p style='text-align:center;color:#5a8aaa;font-size:0.8rem;margin-top:20px;'>"
        "Press the button above to run a full sensor analysis.</p>",
        unsafe_allow_html=True,
    )
    st.stop()

# ── Simulate scanning ─────────────────────────────────────────
with st.spinner("Reading sensors..."):
    time.sleep(1.4)

# ── Critical warnings (pop out immediately) ───────────────────
for issue in ISSUES:
    if issue["critical"]:
        st.error(f"🚨 **Critical:** {issue['label']} — {issue['effect']}")
    else:
        st.warning(f"⚠️ **Warning:** {issue['label']} — {issue['effect']}")

st.divider()

# ── Sensor data ───────────────────────────────────────────────
st.markdown('<div class="section-title">📊 Sensor Data</div>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
c1.metric("Temperature", f"{SENSOR_DATA['temp']} °C")
c2.metric("Humidity",    f"{SENSOR_DATA['humidity']} %")
c3.metric("Light",       f"{SENSOR_DATA['light']} lux")

c4, c5 = st.columns(2)
c4.metric("Soil Moisture", f"{SENSOR_DATA['soil']} %",  delta="Too dry ↓",  delta_color="inverse")
c5.metric("pH Level",      f"{SENSOR_DATA['ph']}",      delta="Too acidic ↓", delta_color="inverse")

st.divider()

# ── pH status ─────────────────────────────────────────────────
st.markdown('<div class="section-title">🧪 pH &amp; Nutrient Status</div>', unsafe_allow_html=True)
with st.expander("⚠ Too Acidic — click to expand", expanded=True):
    st.markdown("**Effect:** Limits nutrient absorption — phosphorus and other minerals become unavailable.")
    st.markdown("**Fix:** Add a small amount of garden lime or pH buffer solution to raise soil pH toward 6.0–7.0.")
    st.progress(int(SENSOR_DATA["ph"] / 14 * 100))
    st.caption(f"Current pH: {SENSOR_DATA['ph']}  |  Optimal range: 6.0 – 7.0")

st.divider()

# ── Camera feed ───────────────────────────────────────────────
st.markdown('<div class="section-title">📷 Camera Feed</div>', unsafe_allow_html=True)
col_img, col_note = st.columns([1, 1])

with col_img:
    st.image(
        "https://images.unsplash.com/photo-1501004318641-b39e6451bec6?w=400&q=80",
        caption="Sample plant image (Raspberry Pi Camera)",
        use_container_width=True,
    )

with col_note:
    st.success(f"📋 **Camera Analysis**\n\n{CAMERA_NOTE}")

st.divider()

# ── Smart insights ────────────────────────────────────────────
st.markdown('<div class="section-title">🧠 Smart Insights</div>', unsafe_allow_html=True)
for insight in INSIGHTS:
    st.markdown(f'<div class="insight-box">▸ {insight}</div>', unsafe_allow_html=True)

st.divider()

# ── Things to fix (bottom summary) ───────────────────────────
st.markdown('<div class="section-title">🔧 Things to Fix</div>', unsafe_allow_html=True)

for issue in sorted(ISSUES, key=lambda x: x["priority"]):
    crit_class = "fix-item critical" if issue["critical"] else "fix-item"
    badge = "🔴 CRITICAL" if issue["critical"] else "🟡 WARNING"
    st.markdown(f"""
    <div class="{crit_class}">
      <h4>{badge} &nbsp; {issue['label']}</h4>
      <p><span>Effect:</span> {issue['effect']}</p>
      <p><span>Fix:</span> {issue['fix']}</p>
    </div>
    """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────
st.markdown("""
<div class="pg-footer">
  ✅ &nbsp; SCAN COMPLETE &nbsp;·&nbsp; ALL SENSORS READ
</div>
""", unsafe_allow_html=True)
