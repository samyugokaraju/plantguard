import streamlit as st
import time

st.set_page_config(page_title="PlantGuard", page_icon="🌱", layout="centered")

st.title("🌱 PlantGuard")
st.caption("Real-Time Plant Health Monitor · Demo Mode")
st.divider()

# Sample data
SENSOR_DATA = {
    "temp":     22.6,
    "humidity": 45.0,
    "light":    312.0,
    "soil":     6.56,
    "ph":       2.26,
}

ISSUES = [
    {
        "label":   "Soil too dry (6.56%)",
        "effect":  "Roots lack water, plant may wilt",
        "fix":     "Water thoroughly until soil is evenly moist",
        "critical": False,
    },
    {
        "label":   "Soil too acidic (pH 2.26)",
        "effect":  "Limits nutrient absorption",
        "fix":     "Add small amount of lime to raise pH",
        "critical": True,
    },
]

INSIGHTS = [
    "Camera shows healthy green colour — visual health confirmed.",
    "Low soil moisture detected. Recommend watering soon to prevent wilting.",
    "Critically low pH (2.26) — nutrient uptake is severely impaired.",
    "Temperature (22.6°C) and humidity (45%) are within optimal range.",
]

if st.button("🔍 Analyse Plant", use_container_width=True):

    with st.spinner("Reading sensors..."):
        time.sleep(1.4)

    # Alerts
    for issue in ISSUES:
        if issue["critical"]:
            st.error(f"🚨 **Critical:** {issue['label']} — {issue['effect']}")
        else:
            st.warning(f"⚠️ **Warning:** {issue['label']} — {issue['effect']}")

    st.divider()

    # Sensor metrics
    st.subheader("📊 Sensor Data")
    c1, c2, c3 = st.columns(3)
    c1.metric("Temperature", f"{SENSOR_DATA['temp']} °C")
    c2.metric("Humidity",    f"{SENSOR_DATA['humidity']} %")
    c3.metric("Light",       f"{SENSOR_DATA['light']} lux")

    c4, c5 = st.columns(2)
    c4.metric("Soil Moisture", f"{SENSOR_DATA['soil']} %",  delta="Too dry",   delta_color="inverse")
    c5.metric("pH Level",      f"{SENSOR_DATA['ph']}",      delta="Too acidic", delta_color="inverse")

    st.divider()

    # pH status
    st.subheader("🧪 pH & Nutrient Status")
    with st.expander("Too Acidic — pH 2.26", expanded=True):
        st.write("**Effect:** Limits nutrient absorption — phosphorus and other minerals become unavailable.")
        st.write("**Fix:** Add garden lime or pH buffer to raise soil pH toward 6.0–7.0.")
        st.progress(int(SENSOR_DATA["ph"] / 14 * 100), text=f"pH {SENSOR_DATA['ph']} (optimal: 6.0–7.0)")

    st.divider()

    # Camera
    st.subheader("📷 Camera Feed")
    col_img, col_note = st.columns([1, 1])
    with col_img:
        st.image(
            "https://images.unsplash.com/photo-1501004318641-b39e6451bec6?w=400&q=80",
            caption="Sample plant image (Raspberry Pi Camera)",
            use_container_width=True,
        )
    with col_note:
        st.success("Plant looks healthy. Leaves are green and vibrant. Continue current care routine.")

    st.divider()

    # Smart insights
    st.subheader("🧠 Smart Insights")
    for insight in INSIGHTS:
        st.info(insight)

    st.divider()

    # Things to fix
    st.subheader("🔧 Things to Fix")
    for issue in ISSUES:
        if issue["critical"]:
            st.error(f"**{issue['label']}**\n\n- **Effect:** {issue['effect']}\n- **Fix:** {issue['fix']}")
        else:
            st.warning(f"**{issue['label']}**\n\n- **Effect:** {issue['effect']}\n- **Fix:** {issue['fix']}")

    st.success("✅ Scan complete — all sensors read.")
