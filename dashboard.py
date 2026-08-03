"""
AutoCorp AI - Live Dashboard
"""

import streamlit as st
import plotly.graph_objects as go
import time
from datetime import datetime

st.set_page_config(page_title="AutoCorp AI", layout="wide")

st.title("🏢 AutoCorp AI - Live Dashboard")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Active Agents", "8/8", "100%")
with col2:
    st.metric("Tasks Completed", "247", "↗ 8%")
with col3:
    st.metric("Success Rate", "98.7%", "↗ 2.3%")
with col4:
    st.metric("Response Time", "0.7s", "↘ 0.2s")

st.markdown("---")
st.subheader("🔄 Agent Workflow")

steps = ["User", "CEO", "PM", "Designer", "Engineer", "QA", "DevOps", "Marketing", "Finance", "Deliver"]

fig = go.Figure()
for i, step in enumerate(steps):
    color = "green" if i == len(steps)-1 else "blue" if i == 0 else "lightblue"
    fig.add_trace(go.Scatter(
        x=[i], y=[0],
        mode='markers+text',
        marker=dict(size=35, color=color),
        text=[step], textposition='top center'
    ))

fig.update_layout(height=150, showlegend=False, xaxis=dict(showticklabels=False), yaxis=dict(showticklabels=False))
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📋 Real-Time Activity")

logs = [
    "👔 CEO: Processing request...",
    "📋 PM: Breaking down tasks...",
    "🎨 Designer: Creating UI...",
    "💻 Engineer: Writing code...",
    "🔍 QA: Testing...",
]

st.text_area("", "\n".join(logs), height=150)

st.caption(f"🔄 Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")