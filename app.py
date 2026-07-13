import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# Set page configuration
st.set_page_config(page_title="BuildSense AI: Brahmaputra Water Health", layout="wide", page_icon="🌊")

# Custom CSS for dark, sleek aesthetic
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
    }
    h1, h2, h3 {
        color: #4dc49e !important;
    }
    .metric-card {
        background-color: #1a1c23;
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #4dc49e;
    }
    .warning-box {
        background-color: #3b2c00;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #f39c12;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

st.title("🌊 BuildSense AI: Environmental Data Prototype")
st.markdown("**Project:** Brahmaputra Water Health Dashboard")
st.markdown("---")

DATA_FILE = "brahmaputra_data.csv"

# Function to load real data
@st.cache_data
def load_data():
    if os.path.exists(DATA_FILE):
        df = pd.read_csv(DATA_FILE)
        # Ensure 'Date' column is parsed as datetime
        if 'Date' in df.columns:
            df['Date'] = pd.to_datetime(df['Date'])
        return df
    else:
        return None

df = load_data()

if df is not None and not df.empty:
    # 2. Top Level Metrics
    col1, col2, col3, col4 = st.columns(4)
    latest = df.iloc[-1]
    
    # We use .get() in case the real CSV uses slightly different column names
    ph_level = latest.get('pH Level', 0)
    turbidity = latest.get('Turbidity (NTU)', 0)
    soil_moisture = latest.get('Soil Moisture (%)', 0)
    flood_risk = latest.get('Flood Risk Index', 0)

    with col1:
        st.markdown(f"<div class='metric-card'><h3>pH Level</h3><h2>{ph_level:.2f}</h2><p>Normal Range: 6.5 - 8.5</p></div>", unsafe_allow_html=True)
    with col2:
        st.markdown(f"<div class='metric-card'><h3>Turbidity</h3><h2>{turbidity:.1f} NTU</h2><p>Water Clarity Indicator</p></div>", unsafe_allow_html=True)
    with col3:
        st.markdown(f"<div class='metric-card'><h3>Soil Moisture</h3><h2>{soil_moisture:.1f}%</h2><p>Foundation Viability</p></div>", unsafe_allow_html=True)
    with col4:
        st.markdown(f"<div class='metric-card'><h3>Flood Risk</h3><h2>{flood_risk:.2f}/1.0</h2><p>Risk Index (Latest)</p></div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # 3. Time Series Charts
    col_a, col_b = st.columns(2)
    
    date_col = 'Date' if 'Date' in df.columns else df.columns[0]

    with col_a:
        st.subheader("Water Health Trends (Historical)")
        fig_water = go.Figure()
        if 'pH Level' in df.columns:
            fig_water.add_trace(go.Scatter(x=df[date_col], y=df['pH Level'], name='pH Level', line=dict(color='#4dc49e')))
        if 'Dissolved Oxygen (mg/L)' in df.columns:
            fig_water.add_trace(go.Scatter(x=df[date_col], y=df['Dissolved Oxygen (mg/L)'], name='Dissolved Oxygen', line=dict(color='#3498db')))
        fig_water.update_layout(plot_bgcolor='#1a1c23', paper_bgcolor='#0e1117', font_color='white', margin=dict(l=20, r=20, t=30, b=20))
        st.plotly_chart(fig_water, use_container_width=True)

    with col_b:
        st.subheader("Land & Flood Risk Analysis")
        if 'Flood Risk Index' in df.columns:
            fig_risk = px.area(df, x=date_col, y='Flood Risk Index', color_discrete_sequence=['#e74c3c'])
            fig_risk.update_layout(plot_bgcolor='#1a1c23', paper_bgcolor='#0e1117', font_color='white', margin=dict(l=20, r=20, t=30, b=20))
            st.plotly_chart(fig_risk, use_container_width=True)
        else:
            st.info("No 'Flood Risk Index' column found in data.")

    # 4. Geospatial Map
    st.subheader("📍 Geospatial Sensor Map (Brahmaputra Basin)")
    if 'lat' in df.columns and 'lon' in df.columns:
        st.map(df[['lat', 'lon']].dropna())
    else:
        st.info("No 'lat' and 'lon' coordinates found in the dataset to plot a map.")

    st.markdown("<br>", unsafe_allow_html=True)

    # 5. AI Executive Risk Assessment (The Teaser)
    st.subheader("🧠 AI Executive Risk Assessment (Preview)")
    
    # Simple logic to determine a dynamic text output based on the latest flood risk
    if flood_risk >= 0.7:
        status_color = "#ff3333"
        status_text = "CRITICAL RISK DETECTED"
        action_text = "Flood Risk Index exceeds safe threshold (0.70+). Immediate suspension of lower-level foundation pouring recommended. Heavy machinery should be moved to higher elevation."
    elif flood_risk >= 0.5:
        status_color = "#f39c12"
        status_text = "ELEVATED RISK"
        action_text = "Soil moisture and water table anomalies detected. Proceed with caution. Daily visual inspections of trench stability are highly recommended."
    else:
        status_color = "#00ff88"
        status_text = "ALL CLEAR"
        action_text = "Environmental parameters are within normal baseline limits. Optimal conditions for pouring concrete and heavy excavation."

    st.markdown(f"""
    <div style='background-color: #1a1c23; border-left: 4px solid {status_color}; padding: 20px; border-radius: 8px;'>
        <h4 style='color: {status_color}; margin-top: 0;'>STATUS: {status_text}</h4>
        <p style='color: #e0e0e0; font-size: 1.1rem; line-height: 1.5;'><b>Current Scan Analysis:</b> {action_text}</p>
        <p style='color: #a0a0a0; font-size: 0.9rem; font-style: italic; margin-bottom: 0;'>*Unlock the Premium tier for full automated PCBA compliance reporting and site-specific predictive modeling.*</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # 6. Data Table
    st.subheader("Raw Sensor Data Log")
    st.dataframe(df, use_container_width=True)

else:
    st.markdown(f"""
    <div class='warning-box'>
        <h3>⚠️ No Data File Found</h3>
        <p>The dashboard is looking for a file named <b>{DATA_FILE}</b> in this directory, but could not find it (or it was empty).</p>
        <p><b>Next Step:</b> Please download the Brahmaputra water data from data.gov.in as a CSV, rename it to <code>{DATA_FILE}</code>, and place it in the <code>D:\downloads\BuildSense_MVP</code> folder.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.markdown("*BuildSense AI Proprietary Dashboard - Environmental & Land Intelligence for Developers*")
