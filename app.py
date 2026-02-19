import streamlit as st
import pandas as pd
import os
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import time

# --- INITIALIZATION ---
st.set_page_config(
    page_title="VisionAI Ultra | Biometric Intelligence",
    page_icon="💠",
    layout="wide",
)

# --- THE "ULTRA" DESIGN SYSTEM (CSS) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;700&family=Syncopate:wght@400;700&display=swap');

    /* Global Overrides */
    html, body, [class*="css"] {
        font-family: 'Space Grotesk', sans-serif;
        background-color: #050505;
        color: #ffffff;
    }

    .main {
        background: linear-gradient(135deg, #050505 0%, #101015 100%);
    }

    /* Pulsing Neon Header */
    @keyframes neonPulse {
        0% { text-shadow: 0 0 10px #00f2fe, 0 0 20px #00f2fe; }
        50% { text-shadow: 0 0 20px #7000ff, 0 0 40px #7000ff; }
        100% { text-shadow: 0 0 10px #00f2fe, 0 0 20px #00f2fe; }
    }

    .ultra-title {
        font-family: 'Syncopate', sans-serif;
        font-size: 4.5rem !important;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(90deg, #00f2fe, #7000ff, #ff00c8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: neonPulse 5s infinite;
        margin-bottom: 0.5rem;
    }

    /* Cyber Card System */
    .cyber-card {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(0, 242, 254, 0.1);
        border-radius: 20px;
        padding: 30px;
        backdrop-filter: blur(15px);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
        overflow: hidden;
    }

    .cyber-card::before {
        content: "";
        position: absolute;
        top: -50%; left: -50%; width: 200%; height: 200%;
        background: conic-gradient(transparent, transparent, transparent, #00f2fe);
        animation: rotate 6s linear infinite;
        opacity: 0.1;
    }

    @keyframes rotate {
        100% { transform: rotate(1turn); }
    }

    .cyber-card:hover {
        transform: translateY(-10px) scale(1.02);
        border-color: #00f2fe;
        box-shadow: 0 10px 30px rgba(0, 242, 254, 0.2);
    }

    .kpi-label {
        font-size: 0.75rem;
        color: #00f2fe;
        text-transform: uppercase;
        letter-spacing: 3px;
        font-weight: 700;
        margin-bottom: 15px;
    }

    .kpi-value {
        font-size: 3rem;
        font-weight: 700;
        color: #fff;
        font-family: 'Syncopate', sans-serif;
    }

    /* Glowing Sidebar */
    section[data-testid="stSidebar"] {
        background: #080808 !important;
        border-right: 1px solid rgba(112, 0, 255, 0.2);
    }

    /* Dataframe Styling */
    .stDataFrame {
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 15px;
    }
</style>
""", unsafe_allow_html=True)

# --- HEADER SECTION ---
st.markdown('<h1 class="ultra-title">VISION_AI_ULTRA</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #666; letter-spacing: 5px;">NEXT-GEN BIOMETRIC ANALYTICS CORE</p>', unsafe_allow_html=True)

attendance_file = "attendance.csv"

if os.path.isfile(attendance_file):
    df = pd.read_csv(attendance_file)
    df['DateTime'] = pd.to_datetime(df['Date'] + ' ' + df['Time'])
    df['Hour'] = df['DateTime'].dt.hour
    df['Day'] = df['DateTime'].dt.day_name()
    
    # --- CYBER SIDEBAR ---
    st.sidebar.markdown("## ⚡ COMMAND_CENTER")
    selected_name = st.sidebar.selectbox("TARGET_IDENTITY", ["ALL_ENTITIES"] + sorted(list(df["Name"].unique())))
    selected_date = st.sidebar.selectbox("TIMELINE_SLICE", ["FULL_HISTORY"] + sorted(list(df["Date"].unique()), reverse=True))

    filtered_df = df.copy()
    if selected_name != "ALL_ENTITIES":
        filtered_df = filtered_df[filtered_df["Name"] == selected_name]
    if selected_date != "FULL_HISTORY":
        filtered_df = filtered_df[filtered_df["Date"] == selected_date]

    # --- KPI GRID ---
    st.markdown("<br>", unsafe_allow_html=True)
    k1, k2, k3, k4 = st.columns(4)
    
    metrics = [
        ("SYSTEM_LOGS", len(filtered_df), k1),
        ("ACTIVE_NODES", len(df["Name"].unique()), k2),
        ("LOCAL_PULSE", len(df[df['Date'] == datetime.now().strftime("%Y-%m-%d")]['Name'].unique()), k3),
        ("PEAK_SYNC", f"{df['Hour'].mode()[0]}:00" if not df.empty else "--", k4)
    ]

    for label, val, col in metrics:
        with col:
            st.markdown(f"""
            <div class="cyber-card">
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{val}</div>
            </div>
            """, unsafe_allow_html=True)

    # --- ADVANCED ANALYTICS ---
    st.markdown("<br><br>", unsafe_allow_html=True)
    c1, c2 = st.columns([1.5, 1])

    with c1:
        st.markdown("### 📊 NEURAL_TRAFFIC_FLOW")
        daily_counts = df.groupby('Date').size().reset_index(name='Hits')
        fig = px.area(daily_counts, x='Date', y='Hits', template="plotly_dark",
                     color_discrete_sequence=['#00f2fe'])
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(showgrid=False), yaxis=dict(gridcolor='rgba(255,255,255,0.05)')
        )
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.markdown("### 💠 IDENTITY_DISTRIBUTION")
        dist = df['Name'].value_counts().reset_index()
        dist.columns = ['Identity', 'Weight']
        fig_pie = px.pie(dist, values='Weight', names='Identity', template="plotly_dark",
                        hole=0.6, color_discrete_sequence=px.colors.sequential.Electric)
        fig_pie.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_pie, use_container_width=True)

    # --- THE HEATMATRIX ---
    st.markdown("### 🗺️ TEMPORAL_SYNC_MATRIX")
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    heat_data = df.groupby(['Day', 'Hour']).size().unstack(fill_value=0).reindex(day_order)
    fig_heat = px.imshow(heat_data, template="plotly_dark", aspect="auto",
                        color_continuous_scale="Viridis")
    fig_heat.update_layout(paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_heat, use_container_width=True)

    # --- SYSTEM LOGS ---
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<p style="font-size: 1.5rem; font-weight: 700; border-left: 5px solid #ff00c8; padding-left: 15px;">💾 ENCRYPTED_ACTIVITY_STREAM</p>', unsafe_allow_html=True)
    
    st.dataframe(
        filtered_df.sort_values(by='DateTime', ascending=False)[['Name', 'Date', 'Time']],
        column_config={
            "Name": st.column_config.TextColumn("IDENTITY_UID"),
            "Date": st.column_config.TextColumn("DATE_STAMP"),
            "Time": st.column_config.TimeColumn("TIME_STAMP", format="HH:mm:ss"),
        },
        width='stretch',
        hide_index=True
    )

    # --- EXPORT ---
    st.sidebar.markdown("---")
    if st.sidebar.button("✨ EXECUTE_SYNC_BALLOONS"):
        st.balloons()
    
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.sidebar.download_button(
        label="📥 DUMP_CORE_DATA (CSV)",
        data=csv,
        file_name=f'vision_ultra_dump_{datetime.now().strftime("%Y%m%d")}.csv',
        mime='text/csv',
    )
else:
    st.markdown("""
        <div style="text-align: center; padding: 150px 0;">
            <h1 style="font-size: 8rem; animation: float 3s infinite;">💠</h1>
            <h2 style="color: #00f2fe; font-family: 'Syncopate';">WAITING_FOR_UPLINK</h2>
            <p style="color: #444; letter-spacing: 5px;">NO BIOMETRIC DATA DETECTED IN LOCAL CLUSTER</p>
        </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("<br><br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; color: #222; font-size: 0.7rem; letter-spacing: 10px;">
    // VISION_AI_ULTRA_CORE_V3.0 // HIGH_SECURE_ENCRYPTION_ENABLED //
</div>
""", unsafe_allow_html=True)
