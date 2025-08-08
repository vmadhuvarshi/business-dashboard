@echo off
echo Starting Business Intelligence Dashboard...
echo.

REM Check if Ollama is running
echo Checking Ollama status...
curl -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Ollama is not running!
    echo Please start Ollama first.
    pause
    exit /b 1
)

echo Ollama is running ✓
echo.

REM Check if phi3 model exists
echo Checking if phi3 model is available...
ollama list | findstr "phi3" >nul
if %errorlevel% neq 0 (
    echo phi3 model not found. Pulling model...
    ollama pull phi3
    if %errorlevel% neq 0 (
        echo ERROR: Failed to pull phi3 model
        pause
        exit /b 1
    )
) else (
    echo phi3 model available ✓
)

echo.
echo Starting Streamlit dashboard...
streamlit run dashboard.py

pause