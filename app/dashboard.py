import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

from src.analysis import trend, anomalies, forecast

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Climate Analyzer", layout="wide")

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data/processed/data.csv")

# ---------------- SAFE CLEANING ----------------
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
df['Month'] = pd.to_numeric(df['Month'], errors='coerce')
df['Temperature'] = pd.to_numeric(df['Temperature'], errors='coerce')
df['Rainfall'] = pd.to_numeric(df['Rainfall'], errors='coerce')
df['Humidity'] = pd.to_numeric(df['Humidity'], errors='coerce')

df = df.dropna()

# ---------------- SIDEBAR ----------------
st.sidebar.title("🌍 Filters")

city = st.sidebar.selectbox("Select City", sorted(df["City"].unique()))

year_range = st.sidebar.slider(
    "Year Range",
    int(df["Year"].min()),
    int(df["Year"].max()),
    (2005, 2025)
)

season_filter = st.sidebar.multiselect(
    "Season",
    df["Season"].unique(),
    default=df["Season"].unique()
)

# ---------------- FILTER DATA (FIX #1) ----------------
filtered_df = df[
    (df["City"] == city) &
    (df["Year"] >= year_range[0]) &
    (df["Year"] <= year_range[1]) &
    (df["Season"].isin(season_filter))
]

# 🚨 SAFE CHECK (VERY IMPORTANT)
if filtered_df.empty:
    st.warning("⚠️ No data available for selected filters. Try changing City / Year / Season.")
    st.stop()

# ---------------- TITLE ----------------
st.title("🌍 Climate Trend Analyzer Dashboard")

# ---------------- TABS ----------------
tabs = st.tabs([
    "📊 Overview",
    "📈 Trend",
    "🔥 Heatmap",
    "📆 Decade",
    "⚠️ Anomaly",
    "🔮 Forecast"
])

# ================= OVERVIEW =================
with tabs[0]:

    st.subheader(f"Overview - {city}")

    col1, col2 = st.columns(2)

    with col1:
        fig, ax = plt.subplots()
        sns.heatmap(filtered_df[['Temperature','Rainfall','Humidity']].corr(), annot=True, ax=ax)
        st.pyplot(fig)

    with col2:
        monthly = filtered_df.groupby('Month')[['Temperature','Rainfall']].mean().reset_index()
        st.plotly_chart(px.bar(monthly, x='Month', y='Temperature'), use_container_width=True)

# ================= TREND =================
with tabs[1]:

    yearly, model = trend(filtered_df)

    if model is None:
        st.warning("⚠️ Not enough data for trend analysis")
    else:
        slope = model.params.get("Year", 0)

        col1, col2, col3 = st.columns(3)
        col1.metric("Slope", round(slope, 4))
        col2.metric("R²", round(model.rsquared, 4))
        col3.metric("p-value", round(model.pvalues.get("Year", 1), 5))

        st.plotly_chart(
            px.line(yearly, x='Year', y='Temperature'),
            use_container_width=True
        )

# ================= HEATMAP =================
with tabs[2]:

    pivot = filtered_df.pivot_table(index='Year', columns='Month', values='Temperature')
    st.plotly_chart(px.imshow(pivot.fillna(0)), use_container_width=True)

# ================= DECADE =================
with tabs[3]:

    filtered_df['Decade'] = (filtered_df['Year']//10)*10
    dec = filtered_df.groupby('Decade')[['Temperature']].mean().reset_index()

    st.plotly_chart(px.bar(dec, x='Decade', y='Temperature'), use_container_width=True)

# ================= ANOMALY =================
with tabs[4]:

    a = anomalies(filtered_df)

    fig = px.scatter(filtered_df, x='Date', y='Temperature')

    if len(a) > 0:
        fig.add_scatter(
            x=a['Date'],
            y=a['Temperature'],
            mode='markers',
            marker=dict(color='red', size=6),
            name="Anomaly"
        )

    st.plotly_chart(fig, use_container_width=True)

# ================= FORECAST =================
with tabs[5]:

    future, pred = forecast(filtered_df)

    st.plotly_chart(
        px.line(x=future.flatten(), y=pred,
                labels={'x': 'Year', 'y': 'Temperature'}),
        use_container_width=True
    )