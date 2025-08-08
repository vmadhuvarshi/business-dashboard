"""
Setup script for Business Intelligence Dashboard
Run this script to verify and setup your environment
"""

import os
import sys
import subprocess
import requests
from pathlib import Path

def check_python_version():
    """Check Python version"""
    version = sys.version_info
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        return False
    return True

def check_ollama():
    """Check if Ollama is running"""
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✓ Ollama is running")
            models = response.json().get("models", [])
            model_names = [model["name"].split(":")[0] for model in models]
            
            if "phi3" in model_names:
                print("✓ phi3 model is available")
            else:
                print("⚠ phi3 model not found. Run: ollama pull phi3")
            return True
        else:
            print("❌ Ollama is not responding correctly")
            return False
    except requests.RequestException:
        print("❌ Ollama is not running. Please start Ollama first")
        return False

def install_dependencies():
    """Install Python dependencies"""
    print("Installing Python dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def create_env_file():
    """Create .env file from template"""
    env_file = Path(".env")
    template_file = Path(".env.template")
    
    if not env_file.exists() and template_file.exists():
        template_content = template_file.read_text()
        env_file.write_text(template_content)
        print("✓ Created .env file from template")
        print("⚠ Please edit .env file with your API keys and settings")
    elif env_file.exists():
        print("✓ .env file already exists")
    else:
        print("❌ .env.template not found")

def check_env_variables():
    """Check environment variables"""
    from dotenv import load_dotenv
    load_dotenv()
    
    required_vars = [
        "OLLAMA_BASE_URL",
        "OLLAMA_MODEL"
    ]
    
    optional_vars = [
        "WEATHER_API_KEY",
        "GITHUB_TOKEN", 
        "GOOGLE_SHEETS_CREDENTIALS_PATH"
    ]
    
    print("\nEnvironment Variables Status:")
    for var in required_vars:
        value = os.getenv(var)
        if value:
            print(f"✓ {var}: {value}")
        else:
            print(f"❌ {var}: Not set (required)")
    
    for var in optional_vars:
        value = os.getenv(var)
        if value:
            print(f"✓ {var}: Set")
        else:
            print(f"⚠ {var}: Not set (optional)")

def setup_google_sheets():
    """Guide for Google Sheets setup"""
    print("\n📋 Google Sheets Setup (Optional):")
    print("1. Go to Google Cloud Console: https://console.cloud.google.com")
    print("2. Create a new project or select existing one")
    print("3. Enable Google Sheets API")
    print("4. Create service account credentials")
    print("5. Download JSON credentials file")
    print("6. Update GOOGLE_SHEETS_CREDENTIALS_PATH in .env file")
    print("7. Share your Google Sheet with the service account email")

def setup_weather_api():
    """Guide for Weather API setup"""
    print("\n🌤️ Weather API Setup (Optional):")
    print("1. Go to OpenWeatherMap: https://openweathermap.org/api")
    print("2. Sign up for free account")
    print("3. Get your API key")
    print("4. Update WEATHER_API_KEY in .env file")

def setup_github_api():
    """Guide for GitHub API setup"""
    print("\n💻 GitHub API Setup (Optional):")
    print("1. Go to GitHub Settings > Developer settings > Personal access tokens")
    print("2. Generate new token with 'repo' permissions")
    print("3. Update GITHUB_TOKEN in .env file")
    print("4. Update GITHUB_REPO with your repository name (owner/repo)")

def main():
    """Main setup function"""
    print("🚀 Business Intelligence Dashboard Setup\n")
    
    # Check Python version
    if not check_python_version():
        return
    
    # Check Ollama
    ollama_ok = check_ollama()
    
    # Install dependencies
    if not install_dependencies():
        return
    
    # Create env file
    create_env_file()
    
    # Check environment variables
    check_env_variables()
    
    # Setup guides
    setup_google_sheets()
    setup_weather_api() 
    setup_github_api()
    
    print("\n" + "="*50)
    if ollama_ok:
        print("✅ Setup completed! You can now run the dashboard:")
        print("   streamlit run dashboard.py")
    else:
        print("⚠ Setup completed with warnings.")
        print("   Please start Ollama and pull phi3 model:")
        print("   ollama pull phi3")
        print("   Then run: streamlit run dashboard.py")
    
    print("\n📝 Don't forget to:")
    print("   1. Edit .env file with your API keys")
    print("   2. Configure at least one data source (Weather/GitHub/Sheets)")
    print("   3. Ensure Ollama is running before starting dashboard")

if __name__ == "__main__":
    main()