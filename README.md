# 🌍 Climate Trend Analyzer

## 📌 Project Overview

The **Climate Trend Analyzer** is a full-stack data science project that analyzes historical climate data to identify temperature trends, rainfall patterns, seasonal variations, anomalies, and future climate forecasts.

It uses **Python, Machine Learning, and Streamlit Dashboard** to simulate a real-world climate analytics system used in environmental research, smart cities, and sustainability planning.

---

## 🎯 Problem Statement

Climate data is complex, large, and noisy. Governments and organizations need tools to:

- Understand long-term climate change trends
- Detect anomalies in weather patterns
- Analyze seasonal variations
- Forecast future climate conditions

This project solves this by converting raw climate data into **interactive insights and predictions**.

---

## 💡 Key Features

✔ City-wise climate filtering  
✔ Temperature trend analysis  
✔ Seasonal pattern detection  
✔ Decade-wise comparison  
✔ Climate anomaly detection (Z-score method)  
✔ Future temperature forecasting  
✔ Interactive Streamlit dashboard  
✔ Clean UI with real-time filters  

---

## 🧠 Tech Stack

| Category | Tools |
|----------|------|
| Language | Python |
| Data Handling | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn |
| Statistics | Statsmodels |
| Dashboard | Streamlit |

---

## 🏗️ Project Architecture

```
Raw Data (CSV)
↓
Data Preprocessing
↓
Feature Engineering (Year, Month, Season)
↓
EDA (Exploration & Visualization)
↓
Trend Analysis (Regression)
↓
Anomaly Detection (Z-score)
↓
Forecasting (Linear Regression)
↓
Streamlit Dashboard
```

---

## 📁 Project Structure

```
Climate-Trend-Analyzer/
│
├── app/
│ └── dashboard.py
│
├── src/
│ ├── init.py
│ ├── preprocessing.py
│ └── analysis.py
│
├── data/
│ ├── raw/
│ └── processed/
│
├── main.py
├── requirements.txt
└── README.md
```

---


## 📊 Dashboard Modules

📌 Overview

Correlation heatmap
Monthly climate patterns

📈 Trend Analysis

Year-wise temperature trend
Regression slope analysis

🔥 Heatmap

Year vs Month temperature visualization

📆 Decade Analysis

Climate change comparison across decades

⚠️ Anomaly Detection

Extreme climate event detection

🔮 Forecast

Future temperature prediction

📈 Insights from Data

Gradual increase in global temperature trends
Seasonal rainfall variation due to monsoon cycles
Some cities show higher warming rates
Anomalies represent extreme climate events

🧪 Dataset Information

This project uses a synthetic climate dataset (2000–2025) containing:

Temperature (°C)
Rainfall (mm)
Humidity (%)
City-wise climate data
Time-series daily observations

🚀 Future Improvements

Integration with NASA / NOAA real datasets
ARIMA & LSTM forecasting models
Real-time weather API integration
Geo-mapping visualization (Folium)
Climate risk scoring system
Cloud deployment (Streamlit Cloud / AWS)


🧠 Learning Outcomes

Time series analysis
Data preprocessing pipelines
Machine learning regression models
Data visualization techniques
Streamlit dashboard development
Real-world project structuring


## 👨‍💻 Author

Shresthaa Maiti