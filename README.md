# 🤖 AI Business Intelligence Copilot

An AI-powered Business Intelligence application built using Streamlit and OpenAI that allows users to analyze datasets using natural language.

## Features

- 📂 Upload CSV & Excel files
- 📊 Interactive Dashboard
- 📈 Automatic Chart Generation
- 🤖 AI Chat Assistant
- 🔍 Dataset Filtering
- 📋 Top & Bottom Analysis
- 📉 Correlation Matrix
- 💡 AI Business Insights
- 📈 Forecasting
- 📥 Download Charts
- 📥 Download Results

## Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- OpenAI API
- Scikit-Learn

## Installation

```bash
git clone <repository>

cd AI-Business-Intelligence-Copilot

pip install -r requirements.txt
```

Create a `.env` file.

```text
OPENAI_API_KEY=your_api_key
```

Run the application.

```bash
streamlit run app.py
```

## Example Questions

```
Total Sales

Average Profit

Show Sales Chart

Show Profit by Region

Top 10 Customers

Bottom 5 Products

Correlation Matrix

Forecast Sales

Show data where Region = West
```

## Project Structure

```
AI-Business-Intelligence-Copilot/
│
├── analytics/
├── chatbot/
├── config/
├── data/
├── utils/
├── app.py
├── requirements.txt
└── README.md
```