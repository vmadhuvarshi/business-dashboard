import requests
import pandas as pd
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import os
from datetime import datetime, timedelta
from typing import Dict, Any, List
import json

class DataCollector:
    """Collect data from various sources for business intelligence"""
    
    def __init__(self):
        self.weather_api_key = os.getenv("WEATHER_API_KEY")
        self.github_token = os.getenv("GITHUB_TOKEN")
        self.github_repo = os.getenv("GITHUB_REPO")
        self.location = os.getenv("WEATHER_LOCATION", "Houston,TX,US")
        
    def get_google_sheets_data(self, sheet_id: str = None) -> Dict[str, Any]:
        """Fetch data from Google Sheets"""
        try:
            sheet_id = sheet_id or os.getenv("GOOGLE_SHEETS_ID")
            credentials_path = os.getenv("GOOGLE_SHEETS_CREDENTIALS_PATH")
            
            if not credentials_path or not os.path.exists(credentials_path):
                return {"error": "Google Sheets credentials not found"}
            
            scope = [
                'https://spreadsheets.google.com/feeds',
                'https://www.googleapis.com/auth/drive'
            ]
            
            credentials = ServiceAccountCredentials.from_json_keyfile_name(
                credentials_path, scope
            )
            client = gspread.authorize(credentials)
            
            sheet = client.open_by_key(sheet_id)
            worksheet = sheet.get_worksheet(0)  # First sheet
            
            data = worksheet.get_all_records()
            
            return {
                "data": data,
                "total_rows": len(data),
                "columns": list(data[0].keys()) if data else [],
                "last_updated": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {"error": f"Failed to fetch Google Sheets data: {str(e)}"}
    
    def get_weather_data(self, location: str = None) -> Dict[str, Any]:
        """Fetch current weather data"""
        try:
            if not self.weather_api_key:
                return {"error": "Weather API key not configured"}
            
            location = location or self.location
            url = f"http://api.openweathermap.org/data/2.5/weather"
            params = {
                "q": location,
                "appid": self.weather_api_key,
                "units": "imperial"
            }
            
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            return {
                "location": data["name"],
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "description": data["weather"][0]["description"],
                "wind_speed": data["wind"]["speed"],
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {"error": f"Failed to fetch weather data: {str(e)}"}
    
    def get_github_activity(self, repo: str = None, days: int = 7) -> Dict[str, Any]:
        """Fetch GitHub repository activity"""
        try:
            if not self.github_token:
                return {"error": "GitHub token not configured"}
            
            repo = repo or self.github_repo
            if not repo:
                return {"error": "GitHub repository not specified"}
            
            headers = {"Authorization": f"token {self.github_token}"}
            
            # Get commits from last N days
            since = (datetime.now() - timedelta(days=days)).isoformat()
            commits_url = f"https://api.github.com/repos/{repo}/commits"
            commits_params = {"since": since}
            
            commits_response = requests.get(commits_url, headers=headers, params=commits_params)
            commits_response.raise_for_status()
            commits = commits_response.json()
            
            # Get pull requests
            pr_url = f"https://api.github.com/repos/{repo}/pulls"
            pr_params = {"state": "all", "sort": "updated", "direction": "desc"}
            
            pr_response = requests.get(pr_url, headers=headers, params=pr_params)
            pr_response.raise_for_status()
            pull_requests = pr_response.json()[:10]  # Last 10 PRs
            
            return {
                "commits_count": len(commits),
                "commits_last_week": len(commits),
                "pull_requests_count": len(pull_requests),
                "open_prs": len([pr for pr in pull_requests if pr["state"] == "open"]),
                "closed_prs": len([pr for pr in pull_requests if pr["state"] == "closed"]),
                "last_commit_date": commits[0]["commit"]["author"]["date"] if commits else None,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {"error": f"Failed to fetch GitHub data: {str(e)}"}
    
    def get_sample_sales_data(self) -> Dict[str, Any]:
        """Generate sample sales data for demonstration"""
        # This would normally come from your actual sales system
        import random
        from datetime import datetime, timedelta
        
        current_date = datetime.now()
        sales_data = []
        
        for i in range(30):  # Last 30 days
            date = current_date - timedelta(days=i)
            daily_sales = {
                "date": date.strftime("%Y-%m-%d"),
                "revenue": round(random.uniform(1000, 5000), 2),
                "orders": random.randint(10, 50),
                "customers": random.randint(8, 45)
            }
            sales_data.append(daily_sales)
        
        total_revenue = sum(day["revenue"] for day in sales_data)
        total_orders = sum(day["orders"] for day in sales_data)
        
        return {
            "daily_data": sales_data,
            "total_revenue": round(total_revenue, 2),
            "total_orders": total_orders,
            "average_daily_revenue": round(total_revenue / len(sales_data), 2),
            "timestamp": datetime.now().isoformat()
        }
    
    def collect_all_data(self) -> Dict[str, Any]:
        """Collect data from all configured sources"""
        data = {
            "collection_time": datetime.now().isoformat(),
            "sales_data": self.get_sample_sales_data(),
            "weather_data": self.get_weather_data(),
            "github_data": self.get_github_activity(),
            "sheets_data": self.get_google_sheets_data()
        }
        
        return data