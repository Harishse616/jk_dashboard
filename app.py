import streamlit as st

st.set_page_config(
    page_title="JK Tyre Dashboard",
    page_icon="🛞",
    layout="wide"
)

st.title("🛞 JK Tyre Curing Process Dashboard")

st.markdown("""
Welcome!

This dashboard analyzes the curing parameters used during tyre manufacturing
and explores their relationship with Shoulder Gauge.

Use the navigation menu on the left to explore the analysis.
""")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Patterns", "2")

with col2:
    st.metric("Types", "2")

with col3:
    st.metric("Analysis", "Correlation + Recipe Finder")

st.info("""
Workflow

Raw Dataset
➡ Cleaning
➡ Pattern & Type Separation
➡ Correlation Analysis
➡ Recipe Recommendation
""")