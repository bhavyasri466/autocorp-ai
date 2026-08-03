import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Get API key
api_key = os.getenv("GROQ_API_KEY")
print(f"API Key loaded: {'✅ Yes' if api_key else '❌ No'}")

if not api_key:
    print("❌ ERROR: API key not found!")
    print("Make sure .env file has: GROQ_API_KEY=your_key_here")
    exit()

from langchain.agents import create_agent
from langchain_groq import ChatGroq

# Create the AI
model = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=api_key
)

# Create CEO
ceo = create_agent(
    model=model,
    tools=[],
    system_prompt="""You are the CEO of AutoCorp AI.
    You are visionary, decisive, and strategic.
    
    When someone gives you a project request:
    1. Understand what they want
    2. Make a decision on the approach
    3. Set a budget (in USD)
    4. Set a timeline (in weeks)
    5. List which teams are needed
    
    Respond with JSON:
    {
        "decision": "Build a mobile fitness app",
        "reasoning": "Users need to track workouts easily",
        "budget": 30000,
        "timeline": "8 weeks",
        "teams": ["Product", "Engineering", "Design", "QA"]
    }
    """
)

# Ask the CEO
user_request = input("📝 What do you want to build? ")
print("\n👔 CEO is thinking...\n")

result = ceo.invoke({
    "messages": [{"role": "user", "content": user_request}]
})

print("📊 CEO's Decision:")
print("=" * 40)
print(result["messages"][-1].content)