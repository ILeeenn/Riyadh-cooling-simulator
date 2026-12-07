
"""
Riyadh Urban Cooling Simulator
Public Geospatial Interface Demonstration

Independent Personal Project
Copyright (c) 2026. All rights reserved.

This file contains a limited illustrative implementation.
The original environmental simulation engine, computational
methodology, and internal integrations are not publicly disclosed.
"""

import streamlit as st
import geemap.foliumap as geemap


# 1. Application Configuration

st.set_page_config(
    page_title="Riyadh Urban Cooling Simulator",
    layout="wide"
)


# 2. Interface Styling

st.markdown(
    """
    <style>
    div[data-testid="stMetric"] {
        background-color: #ffffff;
        padding: 25px;
        border-radius: 15px;
        border-top: 5px solid #2E7D32;
    }

    [data-testid="stMetricValue"] {
        color: #2E7D32;
    }

    [data-testid="stMetricLabel"] {
        color: #444444;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# 3. Session State Management

if "coords" not in st.session_state:
    st.session_state.coords = (24.7136, 46.6753)

if "scenario" not in st.session_state:
    st.session_state.scenario = None


# 4. Public Demonstration Layer

def prepare_demo_scenario(user_input: str) -> dict:
    """
    Stores the submitted scenario for interface demonstration.

    The original AI interpretation, geocoding, satellite
    processing, and environmental modeling components
    are excluded from the public implementation.
    """

    return {
        "user_input": user_input,
        "status": "Demonstration only"
    }


# 5. Application Interface

st.title("Riyadh Urban Cooling Simulator")

st.caption(
    "AI-Powered Geospatial Environmental Simulation"
)

st.info(
    "Public interface demonstration. "
    "The original analytical engine is not included."
)

map_column, results_column = st.columns([2, 1])


# 6. Geospatial Visualization

with map_column:

    interactive_map = geemap.Map(
        center=st.session_state.coords,
        zoom=12
    )

    interactive_map.add_basemap("HYBRID")

    interactive_map.to_streamlit(height=550)


# 7. Results Presentation

with results_column:

    st.subheader("Environmental Analysis")

    st.metric(
        "Land Surface Temperature",
        "Unavailable"
    )

    st.metric(
        "Estimated Cooling Effect",
        "Unavailable"
    )

    if st.session_state.scenario:

        st.success("Scenario received")

        st.write(
            st.session_state.scenario["user_input"]
        )

        st.caption(
            "Environmental computation is excluded "
            "from this public demonstration."
        )


# 8. Natural Language Input Interface

st.divider()

user_input = st.chat_input(
    "Enter a neighborhood and an urban greening scenario..."
)

if user_input:

    st.session_state.scenario = prepare_demo_scenario(
        user_input
    )

    st.rerun()
