import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="Live Presentation", layout="wide")

# Initialize a "slide counter" in session state so you can click through
if 'slide_num' not in st.session_state:
    st.session_state.slide_num = 9

# --- Navigation Bar (Acts like your PPT clicker) ---
st.markdown("<br>", unsafe_allow_html=True)
col_prev, col_title, col_next = st.columns([1, 8, 1])

with col_prev:
    if st.button("⬅️ Prev") and st.session_state.slide_num > 9:
        st.session_state.slide_num -= 1
with col_next:
    if st.button("Next ➡️") and st.session_state.slide_num < 16:
        st.session_state.slide_num += 1

with col_title:
    st.markdown(f"<h3 style='text-align: center; color: #4DA8DA;'>Slide {st.session_state.slide_num} of 22</h3>", unsafe_allow_html=True)

st.markdown("---")

# ==========================================
# SLIDE CONTENT ENGINE
# ==========================================

# SLIDE 9: T=0 Isolation
if st.session_state.slide_num == 9:
    st.title("T = 0 · 01:23:04 AM")
    st.subheader("The Moment of Isolation — Steam Cut Off")
    
    st.info("**01:23:04 AM | April 26, 1986**")
    st.markdown("""
    * **T+0s:** Steam stop valves close — turbine isolated from reactor.
    * **T+3s:** Turbine begins coasting on rotational inertia ($J \cdot \omega$).
    * **T+18s:** Frequency drops below 47.5 Hz — first pump stall warnings.
    * **T+36s:** Voltage collapses below 5.5kV — AVR at maximum excitation.
    """)
    st.warning("The generator transitions from a grid-connected source (stable, 50 Hz) to an isolated island load. The spinning mass is now the ONLY energy source for all cooling pumps.")

# SLIDE 10 & 11: Decay Profile & Motor Stall (Interactive)
elif st.session_state.slide_num in [10, 11]:
    st.title("Voltage Decay & Induction Motor Stall")
    st.subheader(r"Cooling Pump Torque Collapse: $T \propto V^2$")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        # Dual-Axis Plotly Graph from your Physics Page
        timeline_data = pd.DataFrame({
            "Time": [0, 10, 20, 35, 50],
            "Frequency": [50.0, 48.2, 46.0, 43.5, 40.8],
            "Voltage": [6.00, 5.85, 5.60, 5.10, 4.40]
        })
        timeline_data["Torque_Pct"] = (timeline_data["Voltage"] / 6.00)**2 * 100
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=timeline_data["Time"], y=timeline_data["Frequency"], name="Freq (Hz)", line=dict(color="#00bfff", width=3)))
        fig.add_trace(go.Scatter(x=timeline_data["Time"], y=timeline_data["Torque_Pct"], name="Torque (%)", fill='tozeroy', line=dict(color="rgba(255, 69, 0, 0.5)", width=2), yaxis="y2"))
        
        fig.update_layout(
            template="plotly_dark", height=400, hovermode="x unified",
            yaxis=dict(title="Frequency (Hz)", range=[40, 52]),
            yaxis2=dict(title="Torque (%)", range=[0, 105], overlaying="y", side="right")
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### Interactive Stall Demo")
        current_v = st.slider("Simulate 6kV Bus Voltage (kV)", min_value=4.0, max_value=6.0, value=6.0, step=0.1)
        torque_calc = (current_v / 6.0)**2 * 100
        
        if current_v >= 5.6:
            st.success(f"**Torque: {torque_calc:.1f}%**\n\nNormal Flow (8 Pumps)")
        elif current_v >= 5.1:
            st.warning(f"**Torque: {torque_calc:.1f}%**\n\nWarning: Stall Intermittent")
        else:
            st.error(f"**Torque: {torque_calc:.1f}%**\n\nSTALL POINT. Flow: 0%")

# SLIDE 12: The Feedback Loop
elif st.session_state.slide_num == 12:
    st.title("The Feedback Loop")
    st.subheader("Less Water → Steam Voids → Reactivity Spike")
    
    st.error("**Why RBMK Made This Worse:** The RBMK reactor's POSITIVE VOID COEFFICIENT meant that as coolant boiled away, reactivity INCREASED instead of decreased. This turned a power excursion into a runaway explosion.")
    
    # Visual Flowchart using columns
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.error("1. Pump Power Drops")
    c2.warning("2. Coolant Boils (Voids)")
    c3.error("3. Reactivity Spikes")
    c4.warning("4. More Heat Generated")
    c5.error("5. RUNAWAY REACTION")

# SLIDE 13: Power Surge
elif st.session_state.slide_num == 13:
    st.title("The Power Surge")
    st.subheader("From 200 MW to 30,000 MW in Seconds")
    
    m1, m2, m3 = st.columns(3)
    m1.metric("Test Start Power", "200 MW", "Design Minimum")
    m2.metric("Peak Power", "30,000 MW", "+150x Multiplier", delta_color="inverse")
    m3.metric("Timeframe", "~3 Seconds", "Sequence of Destruction")
    
    st.markdown("""
    * **T+36s:** AZ-5 (SCRAM) button pressed by Leonid Toptunov.
    * **T+37s:** Control rods descend — graphite tips enter core FIRST (positive reactivity).
    * **T+38s:** Thermal power spikes to 30,000 MW.
    * **T+40s:** Steam explosion.
    """)

# SLIDE 14: The Explosion (Immersive Map)
elif st.session_state.slide_num == 14:
    st.title("The Explosion")
    st.subheader("Total Loss of Electrical Control & Regional Impact")
    
    # Re-using the dark mode map code here for impact
    map_data = pd.DataFrame({
        "Location": ["Unit 4", "Pripyat", "Kyiv"],
        "Lat": [51.3890, 51.4045, 50.4501],
        "Lon": [30.0990, 30.0542, 30.5234],
        "Color": ["#ff0000", "#8b0000", "#ffff00"],
        "Radius": [20, 15, 8]
    })
    fig = go.Figure(go.Scattermapbox(
        lat=map_data["Lat"], lon=map_data["Lon"], mode='markers+text',
        marker=dict(size=map_data["Radius"]*2, color=map_data["Color"], opacity=0.8),
        text=map_data["Location"], textposition="top right", textfont=dict(color="white")
    ))
    fig.update_layout(mapbox=dict(style="carto-darkmatter", center=dict(lat=51.0, lon=30.3), zoom=7), margin={"r":0,"t":0,"l":0,"b":0}, height=350, paper_bgcolor="#0e1117")
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("**Electrical Consequence:** All AC power lost instantly. 6kV bus destroyed. The exclusion zone remains today.")

# SLIDE 15 & 16: Engineering Analysis
elif st.session_state.slide_num in [15, 16]:
    st.title("Engineering Analysis: Root Causes")
    
    colA, colB = st.columns(2)
    with colA:
        st.subheader("Root Cause 1: AVR Design")
        st.info("The Voltage Regulator Could Not Sustain Field at Low Speeds.")
        st.markdown("""
        * Designed for grid-connected operation ($\geq 48$ Hz).
        * Below 47.5 Hz, AVR over-excited the field winding in a futile attempt to sustain voltage.
        * **Modern Fix:** Digital AVRs (IEEE 421.5) with under-frequency protection.
        """)
        
    with colB:
        st.subheader("Root Cause 2: Protection Failure")
        st.error("The AZ-5 SCRAM Button & Graphite Tip Effect")
        st.markdown("""
        * **Graphite Tip Design:** Displacer tip preceded the boron carbide section.
        * **Positive SCRAM:** Displaced water, briefly REDUCING neutron absorption.
        * **Consequence:** Triggered the runaway reaction it was meant to prevent.
        """)