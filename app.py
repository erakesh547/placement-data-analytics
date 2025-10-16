import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Page setup
st.set_page_config(layout="wide")
st.title("Placement Data Analytics Dashboard")

# --- Load Data ---
try:
    df = pd.read_csv("data.csv")
except FileNotFoundError:
    st.error("⚠️ File 'data.csv' not found. Please upload it.")
    st.stop()

# --- Summary Cards ---
total_students = len(df)
total_branches = df['Branch'].nunique()
total_recruiters = df['Name of the Employer'].nunique()

col1, col2, col3 = st.columns(3)
col1.metric("Total Students", total_students)
col2.metric("Unique Branches", total_branches)
col3.metric("Total Recruiters", total_recruiters)

st.markdown("---")

# --- Side-by-side Charts ---
col4, col5 = st.columns(2)

# 📊 Bar Chart: Year-wise placement count
year_counts = df['Year'].value_counts().sort_index()
fig_bar = px.bar(
    x=year_counts.index,
    y=year_counts.values,
    color=year_counts.index,
    labels={'x': 'Year', 'y': 'Number of Students'},
    title="Year-wise Placement Count"
)
col4.plotly_chart(fig_bar, use_container_width=True, key="bar_chart_unique")

# 🥧 Pie Chart: Year-wise distribution
fig_pie = px.pie(
    names=year_counts.index,
    values=year_counts.values,
    title="Year-wise Distribution"
)
col5.plotly_chart(fig_pie, use_container_width=True, key="pie_chart_unique")

st.markdown("---")

# 🌳 Treemap: Branch-wise placements
branch_counts = df['Branch'].value_counts().reset_index()
branch_counts.columns = ['Branch', 'Count']
fig_treemap = px.treemap(
    branch_counts,
    path=['Branch'],
    values='Count',
    title="Branch-wise Placement Treemap"
)
st.plotly_chart(fig_treemap, use_container_width=True, key="treemap_unique")

st.markdown("---")

# 🌞 Sunburst Chart: Year -> Branch -> Employer
fig_sunburst = px.sunburst(
    df,
    path=['Year', 'Branch', 'Name of the Employer'],
    values=None,
    color='Branch',
    title="Placements: Year → Branch → Employer",
    color_discrete_sequence=px.colors.qualitative.Pastel
)
fig_sunburst.update_layout(
    margin=dict(t=50, l=25, r=25, b=25),
    height=800,
    width=1200
)
st.plotly_chart(fig_sunburst, use_container_width=True, key="sunburst_unique")

st.markdown("---")

# 📋 Full Data Table
st.subheader("Full Placement Data")
st.dataframe(df, use_container_width=True)
