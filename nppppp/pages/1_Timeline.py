import streamlit as st
import time

st.set_page_config(page_title="SBO Timeline", layout="wide")

st.header("⏳ Phase 1: The 01:23:04 AM SBO Timeline")
st.markdown("""
**The 60-Second Gap Problem:** This simulation reconstructs the exact electrical and reactor parameters 
during the deliberate isolation of Unit 4. Watch the critical relationship between generator coast-down 
and reactor thermal power.
""")

# Dashboard layout using columns
col1, col2, col3, col4 = st.columns(4)
freq_metric = col1.empty()
volt_metric = col2.empty()
power_metric = col3.empty()
status_metric = col4.empty()

st.markdown("---")
st.subheader("Event Log")
progress_bar = st.progress(0)
log_container = st.empty()

# Event Data based on the provided Presentation Slides
# Format: (Progress %, Time, Freq(Hz), Voltage(kV), Power(MW), Status, Message, Alert Level)
events = [
    (0, "T+0s", 50.0, 6.00, 200, "NOMINAL", 
     "**01:23:04 AM:** Steam stop valves close. Turbine begins coasting on rotational inertia.", "info"),
     
    (20, "T+10s", 48.2, 5.85, 200, "MARGINAL", 
     "Generator frequency dropping. AVR increasing field current to compensate.", "warning"),
     
    (40, "T+18s", 47.0, 5.70, 210, "WARNING", 
     "Frequency drops below 47.5 Hz. First induction motor pump stall warnings. Coolant flow reducing.", "warning"),
     
    (70, "T+35s", 43.5, 5.10, 250, "CRITICAL", 
     "Voltage collapsing. Pumps stalling (Torque ∝ V²). Coolant boils, creating steam voids. Positive void coefficient increases reactivity.", "error"),
     
    (75, "T+36s", 43.0, 5.00, 300, "SCRAM INITIATED", 
     "**AZ-5 Button Pressed** by Leonid Toptunov. Control rods begin descending.", "error"),
     
    (80, "T+37s", 42.0, 4.80, 1000, "POSITIVE REACTIVITY", 
     "Graphite displacer tips of the control rods enter the core first, displacing water and briefly REDUCING neutron absorption.", "error"),
     
    (90, "T+38s", 41.5, 4.50, 30000, "RUNAWAY EXCURSION", 
     "**Thermal power spikes to 30,000 MW** (150x nominal). Fuel pellets shatter.", "error"),
     
    (100, "T+40s", 0.0, 0.00, 0, "TOTAL COLLAPSE", 
     "**Steam Explosion:** 2,000-tonne reactor lid ejected. Total loss of electrical control and 6kV bus destroyed.", "error")
]

if st.button("▶️ Initiate Isolation Test", type="primary"):
    
    # Run the animation loop
    for pct, t_label, freq, volt, power, stat, msg, alert in events:
        
        # Update metrics with delta (change) indicators
        freq_metric.metric("Frequency (Hz)", f"{freq} Hz", delta=f"{freq-50.0:.1f} Hz" if freq < 50 else None, delta_color="inverse")
        volt_metric.metric("Bus Voltage (kV)", f"{volt} kV", delta=f"{volt-6.0:.2f} kV" if volt < 6 else None, delta_color="inverse")
        
        # Power metric turns red/inverse when it spikes
        if power > 250:
            power_metric.metric("Thermal Power (MW)", f"{power:,} MW", delta=f"+{power-200:,} MW", delta_color="inverse")
        else:
            power_metric.metric("Thermal Power (MW)", f"{power} MW")
            
        status_metric.metric("System Status", stat)
        
        # Update the progress bar
        progress_bar.progress(pct)
        
        # Display the log message
        if alert == "info":
            st.info(f"**{t_label}**: {msg}")
        elif alert == "warning":
            st.warning(f"**{t_label}**: {msg}")
        else:
            st.error(f"**{t_label}**: {msg}")
            
        # Pause for dramatic effect and explanation time during presentation
        time.sleep(3)
        
    st.success("Test sequence concluded. The physical destruction has eliminated all electrical safety systems.")

# Add technical notes at the bottom for reference
with st.expander("View Engineering Notes"):
    st.markdown("""
    * **Kinetic Power:** $P(t) = J \cdot \omega \cdot (d\omega/dt)$
    * **Pump Torque:** $T \propto V^2$
    * **Void Coefficient:** As coolant voids increased due to pump stall, reactivity increased rather than decreased (a fatal design flaw of the RBMK).
    """)