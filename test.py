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

# IMPORTANT: Import ChatGroq
from langchain_groq import ChatGroq

# Create model with explicit API key
model = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=api_key
)

response = model.invoke("Say 'My AI is working perfectly!'")
print(response.content)