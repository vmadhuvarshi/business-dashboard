import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

from data_collector import DataCollector
from ollama_client import OllamaClient

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Business Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-container {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .insight-box {
        background-color: #e8f4fd;
        padding: 1.5rem;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def initialize_services():
    """Initialize data collector and AI client"""
    data_collector = DataCollector()
    ollama_client = OllamaClient()
    
    # Check if Ollama model is available
    if not ollama_client.check_model_availability():
        st.warning(f"Model '{ollama_client.model}' not found. Please pull it first.")
        if st.button("Pull Model"):
            with st.spinner("Pulling model..."):
                if ollama_client.pull_model():
                    st.success("Model pulled successfully!")
                    st.experimental_rerun()
                else:
                    st.error("Failed to pull model. Please check Ollama installation.")
    
    return data_collector, ollama_client

def display_sales_metrics(sales_data):
    """Display sales metrics and charts"""
    st.subheader("📈 Sales Performance")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total Revenue",
            f"${sales_data['total_revenue']:,.2f}",
            delta=f"{sales_data['average_daily_revenue']:.0f} avg/day"
        )
    
    with col2:
        st.metric(
            "Total Orders",
            f"{sales_data['total_orders']:,}",
            delta=f"{sales_data['total_orders']/30:.1f} avg/day"
        )
    
    with col3:
        avg_order_value = sales_data['total_revenue'] / sales_data['total_orders']
        st.metric(
            "Avg Order Value",
            f"${avg_order_value:.2f}"
        )
    
    with col4:
        st.metric(
            "Data Points",
            len(sales_data['daily_data'])
        )
    
    # Sales trend chart
    df = pd.DataFrame(sales_data['daily_data'])
    df['date'] = pd.to_datetime(df['date'])
    
    fig = px.line(df, x='date', y='revenue', title='Daily Revenue Trend')
    fig.update_layout(xaxis_title="Date", yaxis_title="Revenue ($)")
    st.plotly_chart(fig, use_container_width=True)
    
    # Orders vs Revenue scatter
    fig2 = px.scatter(df, x='orders', y='revenue', title='Orders vs Revenue Correlation',
                     hover_data=['date'])
    st.plotly_chart(fig2, use_container_width=True)

def display_weather_impact(weather_data):
    """Display weather information"""
    st.subheader("🌤️ Weather Context")
    
    if "error" in weather_data:
        st.error(weather_data["error"])
        return
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Temperature", f"{weather_data['temperature']:.1f}°F")
    
    with col2:
        st.metric("Feels Like", f"{weather_data['feels_like']:.1f}°F")
    
    with col3:
        st.metric("Humidity", f"{weather_data['humidity']}%")
    
    with col4:
        st.metric("Wind Speed", f"{weather_data['wind_speed']} mph")
    
    st.info(f"Current conditions in {weather_data['location']}: {weather_data['description'].title()}")

def display_github_activity(github_data):
    """Display GitHub development activity"""
    st.subheader("💻 Development Activity")
    
    if "error" in github_data:
        st.warning(github_data["error"])
        return
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Commits (7 days)", github_data['commits_count'])
    
    with col2:
        st.metric("Open PRs", github_data['open_prs'])
    
    with col3:
        st.metric("Closed PRs", github_data['closed_prs'])
    
    if github_data['last_commit_date']:
        st.info(f"Last commit: {github_data['last_commit_date']}")

def display_ai_insights(data, ollama_client):
    """Display AI-generated insights"""
    st.subheader("🤖 AI Business Insights")
    
    if st.button("Generate AI Analysis", type="primary"):
        with st.spinner("Analyzing data with AI..."):
            insights = ollama_client.analyze_business_data(data)
            
            st.markdown('<div class="insight-box">', unsafe_allow_html=True)
            st.markdown(insights)
            st.markdown('</div>', unsafe_allow_html=True)

def main():
    """Main dashboard function"""
    st.markdown('<h1 class="main-header">📊 Business Intelligence Dashboard</h1>', 
                unsafe_allow_html=True)
    
    # Initialize services
    data_collector, ollama_client = initialize_services()
    
    # Sidebar controls
    st.sidebar.header("Dashboard Controls")
    
    auto_refresh = st.sidebar.checkbox("Auto Refresh (30s)", value=False)
    
    if st.sidebar.button("🔄 Refresh Data") or auto_refresh:
        # Clear cache and refresh
        st.cache_data.clear()
    
    # Data collection
    with st.spinner("Collecting business data..."):
        data = data_collector.collect_all_data()
    
    # Display last updated time
    st.sidebar.info(f"Last updated: {data['collection_time'][:19]}")
    
    # Main dashboard content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Sales metrics
        display_sales_metrics(data['sales_data'])
        
        # Weather context
        display_weather_impact(data['weather_data'])
    
    with col2:
        # GitHub activity
        display_github_activity(data['github_data'])
        
        # Google Sheets data summary
        if "error" not in data['sheets_data']:
            st.subheader("📋 Sheets Data")
            sheets_data = data['sheets_data']
            st.metric("Total Rows", sheets_data.get('total_rows', 0))
            if sheets_data.get('columns'):
                st.write("Columns:", ", ".join(sheets_data['columns'][:3]) + 
                        (f" (+{len(sheets_data['columns'])-3} more)" if len(sheets_data['columns']) > 3 else ""))
        else:
            st.subheader("📋 Sheets Data")
            st.warning("Google Sheets not configured")
    
    # AI Insights section
    display_ai_insights(data, ollama_client)
    
    # Raw data expander
    with st.expander("📄 View Raw Data"):
        st.json(data)
    
    # Auto refresh
    if auto_refresh:
        import time
        time.sleep(30)
        st.experimental_rerun()

if __name__ == "__main__":
    main()