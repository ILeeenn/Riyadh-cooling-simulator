import os
import json
import streamlit as st
import ee
import geemap.foliumap as geemap
from geopy.geocoders import Nominatim
from groq import Groq

# --- 1. Page Configuration ---
st.set_page_config(layout="wide", page_title="Riyadh Afforestation Cooling Simulator")

st.markdown("""
    <style>
    .main { background-color: #fcfcfc; }
    div[data-testid="stMetric"] {
        background-color: #ffffff !important;
        padding: 25px !important;
        border-radius: 15px !important;
        border-top: 5px solid #2E7D32 !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.05) !important;
    }
    [data-testid="stMetricValue"] { color: #2E7D32 !important; font-size: 2.5rem !important; }
    [data-testid="stMetricLabel"] { color: #444444 !important; font-size: 1.2rem !important; }
    </style>
    """, unsafe_allow_html=True)

# --- 2. Masked API & Cloud Configuration ---
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "YOUR_GROQ_API_KEY_HERE").strip()
GEE_PROJECT_ID = os.getenv("GEE_PROJECT_ID", "YOUR_GEE_PROJECT_ID_HERE").strip()

client = Groq(api_key=GROQ_API_KEY)

def initialize_ee():
    try:
        ee.Initialize(project=GEE_PROJECT_ID)
    except Exception as e:
        st.error(f"Please authenticate and configure Google Earth Engine: {e}")

initialize_ee()
geolocator = Nominatim(user_agent="riyadh_cooling_sim_public")


# --- 3. Masked Proprietary / Innovative Logic ---
# [MASKED IN PUBLIC VERSION]:
# The full spatial query parameters, LST/NDVI processing pipeline, and calibrated
# arid-climate cooling model are kept in the private repository.
def _masked_cooling_simulation(lat, lon, tree_pct, current_ndvi=0.05):
    """Placeholder cooling estimator for the public masked release."""
    # Masked formula & calibration weights (available in private repository)
    masked_cooling_delta = 0.0
    return masked_cooling_delta


def get_thermal_analysis(lat, lon, tree_pct):
    try:
        # [MASKED IN PUBLIC VERSION]: ROI buffer, cloud threshold, and GEE band/LST logic masked
        roi = ee.Geometry.Point([lon, lat]).buffer(400)
        image = (
            ee.ImageCollection("LANDSAT/LC09/C02/T1_L2")
            .filterBounds(roi)
            .sort("system:time_start", False)
            .first()
        )

        if not image:
            return None, 0, 0, 0

        # [MASKED IN PUBLIC VERSION]: NDVI & LST calculation masked in public branch
        current_temp = 38.0
        current_ndvi = 0.05
        cooling_val = _masked_cooling_simulation(lat, lon, tree_pct, current_ndvi)

        # Placeholder layer for public visualization structure
        simulated_map = image.select("SR_B4").multiply(0).add(current_temp - cooling_val).clip(roi)
        return simulated_map, cooling_val, current_temp, current_ndvi

    except Exception:
        return None, 0, 0, 0


def parse_user_intent(prompt_text):
    """[MASKED IN PUBLIC VERSION]: Custom prompt engineering & fallback rules masked."""
    masked_system_prompt = "Extract target location and afforestation percentage as JSON."
    completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": masked_system_prompt},
            {"role": "user", "content": prompt_text},
        ],
        model="openai/gpt-oss-120b",
        response_format={"type": "json_object"},
    )
    return json.loads(completion.choices[0].message.content)


# --- 4. Session State Management ---
if "map_results" not in st.session_state:
    st.session_state.map_results = None
if "coords" not in st.session_state:
    st.session_state.coords = (24.7136, 46.6753)
if "current_neighborhood" not in st.session_state:
    st.session_state.current_neighborhood = "الرياض"

# --- 5. User Interface ---
st.markdown("<h2 style='text-align: center;'>تأثير التشجير على مدينة الرياض</h2>", unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])

with col1:
    m = geemap.Map(center=st.session_state.coords, zoom=14)
    m.add_basemap("HYBRID")

    if st.session_state.map_results:
        h_map, cv, rt, nv, pct = st.session_state.map_results
        vis = {
            "min": 25,
            "max": 50,
            "palette": [
                "#313695", "#4575b4", "#abd9e9", "#e0f3f8",
                "#fee090", "#fdae61", "#f46d43", "#d73027", "#a50026"
            ],
        }
        m.addLayer(h_map, vis, "الحرارة المتوقعة بعد التشجير", opacity=0.75)
        m.add_colorbar(vis, label="درجة حرارة الأسطح (°C)", orientation="horizontal")

    m.to_streamlit(height=550)

with col2:
    st.markdown("### النتائج")
    if st.session_state.map_results:
        _, cv, rt, nv, p = st.session_state.map_results
        st.success(f"📍 حي {st.session_state.current_neighborhood}")
        st.metric("درجة حرارة الأسطح حالياً", f"{rt:.1f} °C")
        st.metric("مقدار انخفاض درجة الحرارة المتوقع", f"- {cv:.2f} °C")
        st.divider()
    else:
        st.info("أدخل اسم الحي ونسبة التشجير")

# --- 6. Natural Language Input ---
st.divider()
user_input = st.chat_input("اكتب اسم الحي ونسبة التشجير...")

if user_input:
    try:
        data = parse_user_intent(user_input)
        nb = data.get("neighborhood", "Riyadh")
        pct_val = data.get("pct", 10)

        location = geolocator.geocode(f"{nb} Riyadh", timeout=10)
        if location:
            st.session_state.coords = (location.latitude, location.longitude)
            st.session_state.current_neighborhood = nb
            sim_map, cool, temp, ndvi_val = get_thermal_analysis(location.latitude, location.longitude, pct_val)
            st.session_state.map_results = (sim_map, cool, temp, ndvi_val, pct_val)
            st.rerun()
    except Exception as e:
        st.error(f"حدث خطأ: {e}")