"""
Configuration file for AutoCorp AI
Central place for all settings
"""

import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    # API Keys
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    
    # Models
    SMART_MODEL = "llama-3.3-70b-versatile"
    FAST_MODEL = "llama-3.1-8b-instant"
    GEMMA_MODEL = "gemma2-9b-it"
    MIXTRAL_MODEL = "mixtral-8x7b-32768"
    
    # Agent Settings
    MAX_ITERATIONS = 3
    MEMORY_LIMIT = 1000
    FEEDBACK_LOOP_LIMIT = 2
    
    # File Paths
    MEMORY_FILE = "project_memory.pkl"
    LOG_FILE = "autocorp.log"
    
    # Performance
    ENABLE_ENSEMBLE = True
    ENABLE_PERSONALITY = True
    ENABLE_ANALYTICS = True
    
    # Dashboard
    DASHBOARD_PORT = 8501
    API_PORT = 8000
    
    # Debug
    DEBUG = True

config = Config()