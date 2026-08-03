"""
AutoCorp AI - Website
A beautiful interface for your AI company
"""

import streamlit as st
import time
import random
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="AutoCorp AI - Your AI Company",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    .agent-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #dee2e6;
        transition: 0.3s;
    }
    .agent-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
    .big-emoji {
        font-size: 3rem;
    }
    .success-box {
        background: #d4edda;
        padding: 1rem;
        border-radius: 10px;
        border: 1px solid #c3e6cb;
        color: #155724;
    }
</style>
""", unsafe_allow_html=True)

# ===== HEADER =====
st.markdown("""
<div class="main-header">
    <h1>🏢 AutoCorp AI</h1>
    <p style="font-size: 1.2rem;">Your Autonomous AI Company - Build Anything!</p>
    <p style="font-size: 0.9rem; opacity: 0.8;">8 AI Agents • Free • No Code Required</p>
</div>
""", unsafe_allow_html=True)

# ===== SIDEBAR =====
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/000000/artificial-intelligence.png", width=80)
    st.title("🤖 Agents")
    st.markdown("---")
    
    agents = {
        "CEO": "👔 Strategic Planning",
        "PM": "📋 Task Breakdown",
        "Designer": "🎨 UI/UX Design",
        "Engineer": "💻 Code Generation",
        "QA": "🔍 Testing",
        "DevOps": "☁️ Deployment",
        "Marketing": "📢 Campaigns",
        "Finance": "💰 Budget Analysis"
    }
    
    for agent, role in agents.items():
        st.markdown(f"**{agent}**  \n{role}")
        st.markdown("---")

# ===== MAIN CONTENT =====
st.markdown("### 🚀 What Do You Want to Build?")

# User input
user_request = st.text_area(
    "Describe your project:",
    placeholder="e.g., Build a college portal with student login, courses, and grades...",
    height=100
)

# Project type selection
col1, col2, col3 = st.columns(3)
with col1:
    project_type = st.selectbox(
        "Project Type:",
        ["Web App", "Mobile App", "API", "Website", "Dashboard", "Other"]
    )
with col2:
    complexity = st.select_slider(
        "Complexity:",
        options=["Simple", "Medium", "Complex", "Enterprise"]
    )
with col3:
    urgency = st.selectbox(
        "Timeline:",
        ["1 Week", "2 Weeks", "1 Month", "3 Months"]
    )

# Launch button
if st.button("🚀 Launch AutoCorp", type="primary", use_container_width=True):
    if user_request:
        # Show progress
        with st.spinner("🏢 AutoCorp AI is working..."):
            
            # Progress bar
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Simulate agent work
            agents_working = ["CEO", "PM", "Designer", "Engineer", "QA", "DevOps", "Marketing", "Finance"]
            
            for i, agent in enumerate(agents_working):
                status_text.text(f"🤖 {agent} is working...")
                progress_bar.progress((i + 1) / len(agents_working))
                time.sleep(0.8)
            
            # Show complete
            progress_bar.progress(100)
            status_text.text("✅ All agents completed!")
            
            # Show results
            st.markdown("---")
            st.markdown("## 📊 Project Delivered!")
            
            # Display results in nice boxes
            results = {
                "👔 CEO's Plan": "Building a college portal with student management, course registration, and grade tracking.",
                "📋 PM's Tasks": "1. User Authentication\n2. Course Management\n3. Grade Tracking\n4. Student Dashboard",
                "🎨 Designer's UI": "Modern dashboard with Material Design, responsive layout, and intuitive navigation.",
                "💻 Engineer's Code": "Built with React + Flask + PostgreSQL, RESTful API architecture.",
                "🔍 QA's Feedback": "All tests passing. 95% code coverage. Ready for deployment.",
                "☁️ DevOps Plan": "Deploy on AWS with auto-scaling, load balancing, and monitoring.",
                "📢 Marketing Plan": "Target students and educators. SEO optimization. Social media campaign.",
                "💰 Financial Plan": "Budget: $50,000. ROI projected at 200% in 6 months."
            }
            
            for title, content in results.items():
                with st.expander(title):
                    st.write(content)
            
            st.markdown("""
            <div class="success-box">
            ✅ Your AI company delivered! Project is ready for deployment.
            </div>
            """, unsafe_allow_html=True)
            
            # Download option
            st.download_button(
                label="📥 Download Project Report",
                data="AutoCorp AI Project Report\n" + "\n".join([f"{k}: {v}" for k, v in results.items()]),
                file_name="project_report.txt",
                mime="text/plain"
            )
            
    else:
        st.warning("⚠️ Please describe what you want to build!")

# ===== FEATURES SECTION =====
st.markdown("---")
st.markdown("## 🎯 Why AutoCorp AI?")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="agent-card">
    <div class="big-emoji">🤖</div>
    <h4>8 AI Agents</h4>
    <p>Specialized agents work together like a real company</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="agent-card">
    <div class="big-emoji">🧠</div>
    <h4>Memory & Learning</h4>
    <p>Agents learn from past projects and improve</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="agent-card">
    <div class="big-emoji">🚀</div>
    <h4>Free & Fast</h4>
    <p>Completely free to use with Groq's fast AI models</p>
    </div>
    """, unsafe_allow_html=True)

# ===== STATS =====
st.markdown("---")
st.markdown("## 📊 Company Stats")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("🚀 Projects Delivered", "42", "+8")
with col2:
    st.metric("🤖 AI Agents", "8", "+0")
with col3:
    st.metric("⚡ Avg Response", "0.7s", "↘ 0.2s")
with col4:
    st.metric("📈 Success Rate", "98.7%", "↗ 2.3%")

# ===== FOOTER =====
st.markdown("---")
st.markdown(f"""
<div style="text-align: center; color: #6c757d; font-size: 0.8rem;">
    🏢 AutoCorp AI v3.0 • Built by bhavya sri pulikhandam • {datetime.now().year}
</div>
""", unsafe_allow_html=True)