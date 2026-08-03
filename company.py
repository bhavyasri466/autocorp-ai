"""
ULTIMATE NOVEL AUTO CORP AI - Version 3.0
"""

import os
import json
import re
import time
import pickle
import subprocess
import tempfile
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from typing import TypedDict

from config import config
from personality import personality
from memory_system import memory_system
from analytics import analytics
from ensemble import ensemble

# ===== INITIALIZE TRACKER =====
tracker = analytics  # Use the analytics instance as tracker

print("🚀 Starting NOVEL AutoCorp AI Company...")
print("=" * 70)

# Get API key
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("❌ ERROR: API key not found!")
    exit()

# ===== MULTI-MODEL SETUP =====
fast_model = ChatGroq(model="llama-3.1-8b-instant", api_key=api_key)
smart_model = ChatGroq(model="llama-3.3-70b-versatile", api_key=api_key)

# ===== NOVEL FEATURE 1: Agent Hiring System =====
hired_agents = {}

def hire_new_agent(role, reason):
    """CEO hires a new agent"""
    print(f"  📢 CEO hired a new {role}!")
    
    new_agent = create_agent(
        model=smart_model,
        tools=[],
        system_prompt=f"""You are a {role}.
        Reason for hiring: {reason}
        Be professional and brief.
        Express your expertise in your domain.
        """
    )
    hired_agents[role.lower()] = new_agent
    return new_agent

# ===== NOVEL FEATURE 2: Code Execution =====
def execute_python_code(code):
    """Actually run the code"""
    try:
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        result = subprocess.run(
            ["python", temp_file],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        return {
            "success": result.returncode == 0,
            "output": result.stdout[:500],
            "errors": result.stderr[:500]
        }
    except Exception as e:
        return {"success": False, "errors": str(e)}
    finally:
        try: os.unlink(temp_file)
        except: pass

# ===== CREATE AGENTS WITH PERSONALITY =====
agents = {}

def create_personality_agent(name, role, base_prompt):
    """Create agent with unique personality"""
    personality_prompt = personality.get_personality_prompt(role)
    full_prompt = f"{personality_prompt}\n\n{base_prompt}"
    agent = create_agent(model=smart_model, tools=[], system_prompt=full_prompt)
    agents[name] = agent
    return agent

# Create all agents
ceo = create_personality_agent("ceo", "CEO", "You are the CEO. Make strategic decisions. Consider past learnings.")
pm = create_personality_agent("pm", "PM", "You are a Product Manager. Break down tasks.")
designer = create_personality_agent("designer", "Designer", "You are a UI/UX Designer. Describe designs.")
engineer = create_personality_agent("engineer", "Engineer", "You are a Software Engineer. Write code.")
qa = create_personality_agent("qa", "QA", "You are a QA Engineer. Test thoroughly.")
devops = create_personality_agent("devops", "DevOps", "You are a DevOps Engineer. Plan deployment.")
marketing = create_personality_agent("marketing", "Marketing", "You are a Marketing Agent. Create campaigns.")
finance = create_personality_agent("finance", "Finance", "You are a Finance Agent. Calculate costs.")

# ===== STATE =====
class CompanyState(TypedDict):
    request: str
    ceo_plan: str
    pm_tasks: str
    design: str
    engineer_code: str
    qa_feedback: str
    devops_plan: str
    marketing_plan: str
    financial_plan: str
    documentation: str
    iteration: int
    previous_feedback: str
    meeting_notes: str
    leadership_lessons: str
    code_execution: str

# ===== NODE FUNCTIONS =====
def ceo_node(state):
    start = time.time()
    print("👔 CEO is planning...")
    
    result = ceo.invoke({"messages": [{"role": "user", "content": state["request"]}]})
    tracker.track("ceo", start)
    return {"ceo_plan": result["messages"][-1].content}

def pm_node(state):
    start = time.time()
    print("📋 PM is breaking down tasks...")
    result = pm.invoke({"messages": [{"role": "user", "content": state["ceo_plan"]}]})
    tracker.track("pm", start)
    return {"pm_tasks": result["messages"][-1].content}

def designer_node(state):
    start = time.time()
    print("🎨 Designer is creating UI...")
    result = designer.invoke({"messages": [{"role": "user", "content": state["pm_tasks"]}]})
    tracker.track("designer", start)
    return {"design": result["messages"][-1].content}

def engineer_node(state):
    start = time.time()
    print("💻 Engineer is writing code...")
    result = engineer.invoke({"messages": [{"role": "user", "content": state["design"]}]})
    tracker.track("engineer", start)
    return {"engineer_code": result["messages"][-1].content, "iteration": state.get("iteration", 0) + 1}

def qa_node(state):
    start = time.time()
    print("🔍 QA is testing...")
    result = qa.invoke({"messages": [{"role": "user", "content": state["engineer_code"]}]})
    tracker.track("qa", start)
    
    return {"qa_feedback": result["messages"][-1].content}

def devops_node(state):
    start = time.time()
    print("☁️ DevOps is planning deployment...")
    result = devops.invoke({"messages": [{"role": "user", "content": state["engineer_code"]}]})
    tracker.track("devops", start)
    return {"devops_plan": result["messages"][-1].content}

def marketing_node(state):
    start = time.time()
    print("📢 Marketing is creating campaign...")
    result = marketing.invoke({"messages": [{"role": "user", "content": state["pm_tasks"]}]})
    tracker.track("marketing", start)
    return {"marketing_plan": result["messages"][-1].content}

def finance_node(state):
    start = time.time()
    print("💰 Finance is analyzing...")
    result = finance.invoke({"messages": [{"role": "user", "content": state["ceo_plan"]}]})
    tracker.track("finance", start)
    return {"financial_plan": result["messages"][-1].content}

def meeting_node(state):
    print("🤝 Agents are having a meeting...")
    prompt = f"""
    Agents discuss this project:
    
    CEO: {state.get('ceo_plan', '')[:200]}
    PM: {state.get('pm_tasks', '')[:200]}
    Engineer: {state.get('engineer_code', '')[:200]}
    QA: {state.get('qa_feedback', '')[:200]}
    
    What are the key insights and improvements?
    """
    result = smart_model.invoke(prompt)
    return {"meeting_notes": result.content}

def leadership_node(state):
    print("📚 CEO is generating leadership insights...")
    prompt = f"""
    Based on this project, what leadership lessons can we learn?
    Provide 3 key insights.
    
    Project: {state.get('ceo_plan', '')[:300]}
    """
    result = smart_model.invoke(prompt)
    return {"leadership_lessons": result.content}

def should_continue(state):
    iteration = state.get("iteration", 0)
    if iteration >= 2:
        return "done"
    if "fix" in state.get("qa_feedback", "").lower():
        return "continue"
    return "done"

# ===== BUILD GRAPH =====
builder = StateGraph(CompanyState)
builder.add_node("ceo", ceo_node)
builder.add_node("pm", pm_node)
builder.add_node("designer", designer_node)
builder.add_node("engineer", engineer_node)
builder.add_node("qa", qa_node)
builder.add_node("devops", devops_node)
builder.add_node("marketing", marketing_node)
builder.add_node("finance", finance_node)
builder.add_node("meeting", meeting_node)
builder.add_node("leadership", leadership_node)

builder.add_edge(START, "ceo")
builder.add_edge("ceo", "pm")
builder.add_edge("pm", "designer")
builder.add_edge("designer", "engineer")
builder.add_edge("engineer", "qa")

builder.add_conditional_edges(
    "qa",
    should_continue,
    {"continue": "engineer", "done": "devops"}
)

builder.add_edge("devops", "marketing")
builder.add_edge("marketing", "finance")
builder.add_edge("finance", "meeting")
builder.add_edge("meeting", "leadership")
builder.add_edge("leadership", END)

company = builder.compile()

# ===== RUN =====
user_request = input("\n📝 What do you want to build? ")
print()

result = company.invoke({
    "request": user_request,
    "iteration": 0,
    "previous_feedback": ""
})

# Save to memory
memory_system.add_project({
    "request": user_request,
    "success": "Yes",
    "output": result.get("ceo_plan", "")[:200]
})

# ===== OUTPUT =====
print("\n" + "=" * 70)
print("📊 NOVEL COMPANY OUTPUT")
print("=" * 70)

for key, label in [
    ("ceo_plan", "👔 CEO's Plan"),
    ("pm_tasks", "📋 PM's Tasks"),
    ("design", "🎨 Designer's UI"),
    ("engineer_code", "💻 Engineer's Code"),
    ("qa_feedback", "🔍 QA's Feedback"),
    ("devops_plan", "☁️ DevOps Plan"),
    ("marketing_plan", "📢 Marketing Plan"),
    ("financial_plan", "💰 Financial Plan"),
    ("meeting_notes", "🤝 Meeting Notes"),
    ("leadership_lessons", "📚 Leadership Insights")
]:
    if key in result:
        print(f"\n{label}:\n{result[key][:500]}{'...' if len(result[key]) > 500 else ''}\n")

print("\n" + "=" * 70)
print("✅ NOVEL AI company delivered!")
print("=" * 70)

# Save to file
with open(f"novel_output_{int(time.time())}.txt", "w", encoding="utf-8") as f:
    f.write("NOVEL AUTO CORP AI OUTPUT\n")
    f.write("=" * 70 + "\n\n")
    for key, label in [
        ("ceo_plan", "CEO's Plan"),
        ("pm_tasks", "PM's Tasks"),
        ("design", "Designer's UI"),
        ("engineer_code", "Engineer's Code"),
        ("qa_feedback", "QA's Feedback"),
        ("devops_plan", "DevOps Plan"),
        ("marketing_plan", "Marketing Plan"),
        ("financial_plan", "Financial Plan"),
        ("meeting_notes", "Meeting Notes"),
        ("leadership_lessons", "Leadership Lessons")
    ]:
        if key in result:
            f.write(f"{label}:\n{result[key]}\n\n")

print(f"\n💾 Output saved to file!")