import os
from typing import Dict, Any
import json

class MCPConfig:
    """Configuration for MCP servers"""
    
    def __init__(self):
        self.servers = {
            "google_sheets": {
                "command": "python",
                "args": ["-m", "mcp_server_google_sheets"],
                "env": {
                    "GOOGLE_APPLICATION_CREDENTIALS": os.getenv("GOOGLE_SHEETS_CREDENTIALS_PATH"),
                    "GOOGLE_SHEETS_ID": os.getenv("GOOGLE_SHEETS_ID")
                }
            },
            "web_scraper": {
                "command": "python", 
                "args": ["-m", "mcp_server_web"],
                "env": {}
            },
            "weather": {
                "command": "python",
                "args": ["-m", "mcp_server_weather"], 
                "env": {
                    "WEATHER_API_KEY": os.getenv("WEATHER_API_KEY"),
                    "DEFAULT_LOCATION": os.getenv("WEATHER_LOCATION", "Houston,TX,US")
                }
            },
            "github": {
                "command": "python",
                "args": ["-m", "mcp_server_github"],
                "env": {
                    "GITHUB_TOKEN": os.getenv("GITHUB_TOKEN"),
                    "GITHUB_REPO": os.getenv("GITHUB_REPO")
                }
            }
        }
    
    def get_server_config(self, server_name: str) -> Dict[str, Any]:
        """Get configuration for a specific MCP server"""
        return self.servers.get(server_name, {})
    
    def save_config(self, filepath: str = "mcp_servers.json"):
        """Save MCP configuration to file"""
        with open(filepath, 'w') as f:
            json.dump(self.servers, f, indent=2)
    
    def load_config(self, filepath: str = "mcp_servers.json"):
        """Load MCP configuration from file"""
        try:
            with open(filepath, 'r') as f:
                self.servers = json.load(f)
        except FileNotFoundError:
            print(f"Config file {filepath} not found, using default configuration")