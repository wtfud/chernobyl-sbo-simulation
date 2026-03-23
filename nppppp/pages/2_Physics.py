import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="Grid Physics", layout="wide")

st.header("📉 Electromechanical Physics: The 60-Second Gap")
st.markdown("""
This graph correlates the electrical decay of the generator with the mechanical failure of the cooling pumps. 
Notice how the **Pump Torque** collapses exponentially as voltage drops ($T \propto V^2$).
""")

# 1. Exact Data Points matching the Timeline (Page 1)
timeline_data = pd.DataFrame({
    "Time": [0, 10, 18, 35, 36, 37, 38],
    "Frequency": [50.0, 48.2, 47.0, 43.5, 43.0, 42.0, 41.5],
    "Voltage": [6.00, 5.85, 5.70, 5.10, 5.00, 4.80, 4.50]
})

# Calculate Torque Percentage: T = (V / V_nominal)^2 * 100
timeline_data["Torque_Pct"] = (timeline_data["Voltage"] / 6.00)**2 * 100

# 2. Create a Dual-Axis Plotly Figure
fig = make_subplots(specs=[[{"secondary_y": True}]])

# Add Frequency Line (Left Y-Axis)
fig.add_trace(
    go.Scatter(x=timeline_data["Time"], y=timeline_data["Frequency"], 
               name="Frequency (Hz)", mode="lines+markers", line=dict(color="#00bfff", width=3, shape="spline")),
    secondary_y=False,
)

# Add Voltage Line (Right Y-Axis)
fig.add_trace(
    go.Scatter(x=timeline_data["Time"], y=timeline_data["Voltage"], 
               name="Voltage (kV)", mode="lines+markers", line=dict(color="#ffbf00", width=3, shape="spline")),
    secondary_y=True,
)

# Add Torque Line (Secondary Y-Axis, scaled for visual comparison)
fig.add_trace(
    go.Scatter(x=timeline_data["Time"], y=timeline_data["Torque_Pct"]/10, 
               name="Pump Torque (Scaled %)", mode="lines", fill='tozeroy', 
               line=dict(color="rgba(255, 69, 0, 0.5)", width=2, shape="spline")),
    secondary_y=True,
)

# 3. Add Vertical Annotations matching the Timeline Events
events = [
    (0, "T+0s: Isolation"),
    (18, "T+18s: Stall Warning"),
    (35, "T+35s: Voltage Collapse"),
    (36, "T+36s: AZ-5 SCRAM"),
    (38, "T+38s: Power Excursion")
]

for t_val, label in events:
    fig.add_vline(x=t_val, line_width=1, line_dash="dash", line_color="gray")
    fig.add_annotation(x=t_val, y=51 if t_val < 30 else 40, 
                       text=label, showarrow=False, textangle=-90, 
                       yanchor="bottom", font=dict(color="white", size=12))

# 4. Configure Layout
fig.update_layout(
    title="Generator Coast-Down vs. Pump Torque Collapse",
    xaxis_title="Time Since Isolation (Seconds)",
    template="plotly_dark",
    hovermode="x unified",
    height=550,
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
)

fig.update_yaxes(title_text="<b>Frequency (Hz)</b>", range=[38, 52], secondary_y=False)
fig.update_yaxes(title_text="<b>Voltage (kV)</b> / Torque", range=[3, 6.5], secondary_y=True)

st.plotly_chart(fig, use_container_width=True)

# 5. Interactive Presentation Tool for the Speaker
st.markdown("---")
st.subheader("⚙️ Interactive Demonstration: Induction Motor Stall")
st.markdown("Use this slider during your presentation to demonstrate the non-linear relationship of $T \propto V^2$.")

col1, col2 = st.columns([2, 1])

with col1:
    # Slider for the presenter to drag
    current_v = st.slider("Simulate 6kV Bus Voltage Drop", min_value=3.0, max_value=6.0, value=6.0, step=0.1)
    
    # Mathematical calculation
    torque_calc = (current_v / 6.0)**2 * 100

with col2:
    # Dynamic warning logic
    if current_v >= 5.5:
        st.success(f"**Pump Torque: {torque_calc:.1f}%**\n\nFlow is sufficient. Reactor cooling maintained.")
    elif current_v >= 4.5:
        st.warning(f"**Pump Torque: {torque_calc:.1f}%**\n\nMotors struggling. Coolant boiling begins. Void coefficient rising.")
    else:
        st.error(f"**Pump Torque: {torque_calc:.1f}%**\n\nSTALL CONDITION. Pumps have failed. Rapid core overheating.")

with st.expander("Show Electrical Equations"):
    st.latex(r"P(t) = J \cdot \omega \cdot \frac{d\omega}{dt}")
    st.markdown("Where $J$ is the moment of inertia, $\omega$ is angular velocity.")
    st.latex(r"\text{Torque}_{motor} \propto (\text{Voltage}_{bus})^2")