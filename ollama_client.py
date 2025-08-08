import requests
import json
import os
from typing import Dict, Any, List
from dotenv import load_dotenv

load_dotenv()

class OllamaClient:
    """Client for interacting with Ollama API"""
    
    def __init__(self, base_url: str = None, model: str = None):
        self.base_url = base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.model = model or os.getenv("OLLAMA_MODEL", "phi3")
    
    def generate_response(self, prompt: str, context: Dict[str, Any] = None) -> str:
        """Generate response using Ollama model"""
        url = f"{self.base_url}/api/generate"
        
        # Prepare the full prompt with context
        full_prompt = self._prepare_prompt(prompt, context)
        
        payload = {
            "model": self.model,
            "prompt": full_prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "top_p": 0.9,
                "max_tokens": 1000
            }
        }
        
        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            result = response.json()
            return result.get("response", "No response generated")
        except requests.RequestException as e:
            return f"Error connecting to Ollama: {str(e)}"
    
    def _prepare_prompt(self, prompt: str, context: Dict[str, Any] = None) -> str:
        """Prepare prompt with context for business intelligence analysis"""
        if not context:
            return prompt
        
        context_str = "Business Intelligence Context:\n"
        
        if "sales_data" in context:
            context_str += f"Sales Data: {context['sales_data']}\n"
        
        if "weather_data" in context:
            context_str += f"Weather Data: {context['weather_data']}\n"
        
        if "github_data" in context:
            context_str += f"Development Activity: {context['github_data']}\n"
        
        context_str += f"\nAnalysis Request: {prompt}\n"
        context_str += "\nProvide insights, trends, and actionable recommendations based on this data."
        
        return context_str
    
    def analyze_business_data(self, data: Dict[str, Any]) -> str:
        """Analyze business data and provide insights"""
        prompt = """
        Analyze the provided business data and provide:
        1. Key trends and patterns
        2. Performance indicators
        3. Potential correlations between different data sources
        4. Actionable business recommendations
        5. Areas that need attention or improvement
        
        Format your response with clear headings and bullet points for easy reading.
        """
        
        return self.generate_response(prompt, data)
    
    def check_model_availability(self) -> bool:
        """Check if the specified model is available in Ollama"""
        try:
            url = f"{self.base_url}/api/tags"
            response = requests.get(url)
            response.raise_for_status()
            models = response.json().get("models", [])
            model_names = [model["name"].split(":")[0] for model in models]
            return self.model in model_names
        except:
            return False
    
    def pull_model(self) -> bool:
        """Pull the model if it's not available"""
        url = f"{self.base_url}/api/pull"
        payload = {"name": self.model}
        
        try:
            response = requests.post(url, json=payload)
            return response.status_code == 200
        except:
            return False