# Business Intelligence Dashboard

An automated business intelligence dashboard that integrates multiple data sources and uses phi3 AI model via Ollama for intelligent analysis and insights.

## Features

- **Sales Performance Tracking**: Monitor revenue, orders, and trends
- **Weather Context**: Understand how weather might impact business
- **Development Activity**: Track GitHub repository activity
- **Google Sheets Integration**: Pull data from spreadsheets
- **AI-Powered Insights**: Get intelligent analysis using phi3 model
- **Real-time Updates**: Auto-refresh functionality
- **Interactive Visualizations**: Charts and metrics using Plotly

## Prerequisites

- Windows 10/11
- Python 3.8+
- Ollama installed and running
- Cursor IDE (recommended)

## Quick Start

### 1. Clone or Download Files

Create a new folder for your project and save all the provided files:

```
business-dashboard/
├── requirements.txt
├── .env.template
├── dashboard.py
├── data_collector.py
├── ollama_client.py
├── mcp_config.py
├── setup.py
├── run_dashboard.bat
└── README.md
```

### 2. Setup Environment

1. Open terminal in your project folder
2. Run the setup script:
   ```bash
   python setup.py
   ```

3. Copy `.env.template` to `.env` and configure:
   ```bash
   copy .env.template .env
   ```

### 3. Configure API Keys (Optional but Recommended)

Edit `.env` file with your API keys:

#### Weather API (Free)
- Sign up at [OpenWeatherMap](https://openweathermap.org/api)
- Get free API key
- Add to `WEATHER_API_KEY=your_key_here`

#### GitHub API (Free)
- Go to GitHub Settings → Developer settings → Personal access tokens
- Create token with `repo` permissions
- Add to `GITHUB_TOKEN=your_token_here`
- Set `GITHUB_REPO=yourusername/yourrepo`

#### Google Sheets (Optional)
- Go to [Google Cloud Console](https://console.cloud.google.com)
- Enable Google Sheets API
- Create service account, download JSON credentials
- Set `GOOGLE_SHEETS_CREDENTIALS_PATH=path/to/credentials.json`
- Share your sheet with service account email

### 4. Start Ollama and Dashboard

#### Option A: Use the batch file (Windows)
```bash
run_dashboard.bat
```

#### Option B: Manual start
1. Ensure Ollama is running:
   ```bash
   ollama serve
   ```

2. Pull phi3 model if needed:
   ```bash
   ollama pull phi3
   ```

3. Start dashboard:
   ```bash
   streamlit run dashboard.py
   ```

### 5. Access Dashboard

Open your browser and go to: `http://localhost:8501`

## File Structure Explained

### Core Files

- **`dashboard.py`**: Main Streamlit application with UI components
- **`data_collector.py`**: Handles data collection from various APIs
- **`ollama_client.py`**: Manages communication with Ollama/phi3
- **`mcp_config.py`**: Configuration for MCP servers (future expansion)

### Configuration Files

- **`.env`**: Environment variables (API keys, settings)
- **`requirements.txt`**: Python dependencies

### Utility Files

- **`setup.py`**: Environment setup and validation script
- **`run_dashboard.bat`**: Windows batch file to start everything

## Dashboard Features

### 📈 Sales Performance
- Daily revenue trends
- Order volume tracking
- Average order value
- Sales correlation analysis

### 🌤️ Weather Context
- Current weather conditions
- Temperature and humidity
- Weather impact on business (analyzed by AI)

### 💻 Development Activity
- GitHub commit tracking
- Pull request monitoring
- Development velocity metrics

### 🤖 AI Insights
- Automated data analysis using phi3
- Trend identification
- Business recommendations
- Correlation discovery

## Customization

### Adding New Data Sources

1. Add new methods to `DataCollector` class
2. Update `collect_all_data()` method
3. Create display functions in `dashboard.py`
4. Add configuration to `.env`

### Modifying AI Analysis

Edit the `analyze_business_data()` method in `ollama_client.py` to customize:
- Analysis prompts
- Output formatting
- Response parameters

### Styling

Modify the CSS in `dashboard.py` to change:
- Colors and themes
- Layout and spacing
- Component styling

## Troubleshooting

### Common Issues

**Ollama Connection Error**
- Ensure Ollama is running: `ollama serve`
- Check if phi3 model is installed: `ollama list`
- Pull model if missing: `ollama pull phi3`

**API Key Errors**
- Verify API keys in `.env` file
- Check API key permissions and quotas
- Ensure service accounts are configured correctly

**Import Errors**
- Run: `pip install -r requirements.txt`
- Check Python version (3.8+ required)
- Verify all files are in the same directory

**Streamlit Issues**
- Clear cache: Click "Clear Cache" in Streamlit menu
- Restart application
- Check terminal for error messages

### Getting Help

1. Check terminal/console for error messages
2. Verify all API keys are correct
3. Ensure Ollama is running and phi3 is available
4. Try running `python setup.py` again

## Next Steps

### Enhancements You Can Add

1. **Database Integration**: Connect to PostgreSQL, MySQL, or SQLite
2. **Email Reports**: Automated daily/weekly insights via email
3. **Slack Integration**: Push alerts and insights to Slack channels
4. **More Data Sources**: CRM, social media, advertising platforms
5. **Advanced Analytics**: Forecasting, anomaly detection, A/B testing
6. **User Authentication**: Multi-user access with role-based permissions

### MCP Server Integration

The dashboard is designed to work with MCP (Model Context Protocol) servers for extended functionality. Future versions can integrate with:

- File system MCP servers
- Database MCP servers  
- API integration MCP servers
- Custom business logic MCP servers

## License

This project is provided as-is for educational and business use.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Verify your setup with `python setup.py`
3. Review Ollama and API documentation
4. Check Streamlit documentation for UI issues