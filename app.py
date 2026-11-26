import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="F1 Race Intelligence Dashboard", layout="wide")
st.title("🏎️ Formula 1 Race Intelligence Dashboard")
st.markdown("Interactive companion template for `F1 Racing Project Dataset.xlsx`")

uploaded_file = st.sidebar.file_uploader("Upload F1 Racing Project Dataset.xlsx", type=["xlsx"])

if uploaded_file:
    xls = pd.ExcelFile(uploaded_file)
    st.sidebar.success(f"Loaded sheets: {', '.join(xls.sheet_names)}")
    
    circuits = pd.read_excel(xls, "circuits") if "circuits" in xls.sheet_names else None
    race_results = pd.read_excel(xls, "race_results") if "race_results" in xls.sheet_names else None
    lap_intel = pd.read_excel(xls, "lap_intelligence") if "lap_intelligence" in xls.sheet_names else None

    if race_results is not None and circuits is not None:
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Competing Teams", race_results["Team"].nunique() if "Team" in race_results else 10)
        col2.metric("Seasons in Play", race_results["Season"].nunique() if "Season" in race_results else 17)
        col3.metric("Race Outcomes Logged", f"{len(race_results):,}")
        col4.metric("Circuits Showcased", len(circuits))

        st.divider()
        left, right = st.columns(2)

        with left:
            st.subheader("Circuit Track Type Distribution")
            if "type" in circuits.columns:
                fig_type = px.pie(circuits, names="type", hole=0.45, title="Permanent vs. Street Circuits")
                st.plotly_chart(fig_type, use_container_width=True)

        with right:
            st.subheader("Circuit Elevation vs. Lap Length")
            if {"lap_km", "altitude_m", "circuit_name", "type"}.issubset(circuits.columns):
                fig_alt = px.scatter(
                    circuits, x="lap_km", y="altitude_m", color="type",
                    hover_name="circuit_name", labels={"lap_km": "Lap Length (km)", "altitude_m": "Altitude (m)"}
                )
                st.plotly_chart(fig_alt, use_container_width=True)

        if {"Driver", "Points"}.issubset(race_results.columns):
            st.subheader("Driver Performance Leaderboard")
            top_drivers = race_results.groupby("Driver")["Points"].sum().sort_values(ascending=False).head(10).reset_index()
            fig_drv = px.bar(top_drivers, x="Driver", y="Points", color="Driver")
            st.plotly_chart(fig_drv, use_container_width=True)

        if lap_intel is not None and "Tyre Compound" in lap_intel.columns:
            st.subheader("Tyre Compound Usage Distribution")
            fig_tyre = px.pie(lap_intel, names="Tyre Compound", hole=0.4)
            st.plotly_chart(fig_tyre, use_container_width=True)
else:
    st.info("👈 Upload `F1 Racing Project Dataset.xlsx` in the sidebar to render live interactive charts.")
