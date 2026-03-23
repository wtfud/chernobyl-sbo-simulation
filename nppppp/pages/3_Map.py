import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Regional Impact Map", layout="wide")

st.header("🗺️ Regional Grid Impact & Blackout Map")
st.markdown("""
This interactive map models the immediate electrical aftermath of the Unit 4 destruction. 
Hover over the markers to see the specific electrical status of each sector.
""")

# Technical data for the affected regions
data = pd.DataFrame({
    "Location": [
        "Unit 4 Reactor (Epicenter)", 
        "Pripyat City", 
        "Chernobyl Town", 
        "Slavutych Grid Tie", 
        "Ivankiv Substation", 
        "Kyiv Load Center"
    ],
    "Lat": [51.3890, 51.4045, 51.2763, 51.5200, 50.9386, 50.4501],
    "Lon": [30.0990, 30.0542, 30.2219, 30.7300, 29.9050, 30.5234],
    "Grid_Status": [
        "Generation Lost / 6kV Bus Destroyed", 
        "Complete Blackout (Local Grid Failure)", 
        "Complete Blackout (Local Grid Failure)", 
        "Islanded / Disconnected from Main Grid", 
        "Automated Under-Frequency Load Shedding", 
        "Frequency Transient (Stabilized by Wider Grid)"
    ],
    "Radius": [18, 14, 12, 10, 8, 8],
    "Color": ["#ff0000", "#8b0000", "#8b0000", "#ff8800", "#ffaa00", "#ffff00"]
})

# Create the immersive Plotly map
fig = go.Figure()

# Add the interactive data points
fig.add_trace(go.Scattermapbox(
    lat=data["Lat"],
    lon=data["Lon"],
    mode='markers+text',
    marker=go.scattermapbox.Marker(
        size=data["Radius"] * 2,
        color=data["Color"],
        opacity=0.85
    ),
    text=data["Location"],
    textposition="top right",
    textfont=dict(color="white", size=12),
    hoverinfo="text",
    hovertext="<b>" + data["Location"] + "</b><br>Status: " + data["Grid_Status"]
))

# Configure the map layout for a "Blackout" feel
fig.update_layout(
    mapbox=dict(
        style="carto-darkmatter",  # Dark theme represents the blackout beautifully
        center=dict(lat=51.1, lon=30.3),
        zoom=7.5,
    ),
    margin={"r":0,"t":0,"l":0,"b":0},
    height=600,
    paper_bgcolor="#0e1117",
    plot_bgcolor="#0e1117"
)

# Render the map in Streamlit
st.plotly_chart(fig, use_container_width=True)

# Add a technical legend at the bottom
st.markdown("---")
st.subheader("Electrical Status Legend")
col1, col2, col3 = st.columns(3)

with col1:
    st.error("""
    🔴 **Total Blackout Zone** Immediate vicinity (Pripyat, Chernobyl). The 6kV auxiliary and regional switchyards were physically destroyed or tripped, plunging the area into darkness.
    """)

with col2:
    st.warning("""
    🟠 **Load Shedding Zone** Substations that detected the massive frequency drop from the loss of the 1000MW generator and automatically disconnected non-essential loads.
    """)

with col3:
    st.info("""
    🟡 **Transient Zone** Major load centers (like Kyiv) that experienced a voltage/frequency dip, but were ultimately stabilized by the massive inertia of the wider Soviet synchronous grid.
    """)