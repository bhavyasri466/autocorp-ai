"""
Multi-Model Ensemble System
Vote between multiple AI models for best response
"""

from langchain_groq import ChatGroq
from config import config
import time

class ModelEnsemble:
    def __init__(self, api_key):
        self.api_key = api_key
        self.models = {
            "smart": ChatGroq(model=config.SMART_MODEL, api_key=api_key),
            "fast": ChatGroq(model=config.FAST_MODEL, api_key=api_key),
            "gemma": ChatGroq(model=config.GEMMA_MODEL, api_key=api_key),
            "mixtral": ChatGroq(model=config.MIXTRAL_MODEL, api_key=api_key)
        }
        self.model_names = {
            "smart": config.SMART_MODEL,
            "fast": config.FAST_MODEL,
            "gemma": config.GEMMA_MODEL,
            "mixtral": config.MIXTRAL_MODEL
        }
    
    def get_response(self, prompt, model_name="smart"):
        """Get response from a specific model"""
        try:
            model = self.models.get(model_name, self.models["smart"])
            start_time = time.time()
            response = model.invoke(prompt)
            elapsed = time.time() - start_time
            
            return {
                "content": response.content,
                "model": self.model_names[model_name],
                "time": elapsed
            }
        except Exception as e:
            return {
                "content": f"Error: {str(e)}",
                "model": self.model_names.get(model_name, "Unknown"),
                "time": 0
            }
    
    def ensemble_vote(self, prompt, models=["smart", "fast"], method="length"):
        """Get responses from multiple models and vote"""
        responses = {}
        errors = []
        
        for model_name in models:
            try:
                result = self.get_response(prompt, model_name)
                responses[model_name] = result
            except Exception as e:
                errors.append(f"{model_name}: {str(e)}")
        
        if not responses:
            return {
                "error": "All models failed",
                "errors": errors
            }
        
        if method == "length":
            best_model = max(responses.keys(), key=lambda x: len(responses[x]["content"]))
            best_response = responses[best_model]
        elif method == "fastest":
            best_model = min(responses.keys(), key=lambda x: responses[x]["time"])
            best_response = responses[best_model]
        else:
            best_model = "smart" if "smart" in responses else list(responses.keys())[0]
            best_response = responses[best_model]
        
        return {
            "responses": responses,
            "best": best_response,
            "best_model": best_model,
            "method": method,
            "errors": errors if errors else None
        }

ensemble = ModelEnsemble(config.GROQ_API_KEY)