import pandas as pd
import numpy as np

def generate():
    dates = pd.date_range("2000-01-01", "2025-12-31", freq="D")

    cities = [
        "Delhi", "Mumbai", "Chennai", "Bangalore", "Kolkata",
        "Hyderabad", "Pune", "Ahmedabad", "Jaipur", "Lucknow",
        "Bhopal", "Patna", "Chandigarh", "Surat", "Indore",
        "Nagpur", "Visakhapatnam", "Coimbatore", "Kochi", "Guwahati"
    ]

    data = []

    for city in cities:

        # 🌡️ Different base temp per city (realism)
        if city in ["Delhi", "Jaipur", "Ahmedabad", "Nagpur"]:
            base_temp = 30
        elif city in ["Mumbai", "Kochi", "Chennai", "Visakhapatnam"]:
            base_temp = 28
        elif city in ["Bangalore", "Pune", "Chandigarh"]:
            base_temp = 24
        else:
            base_temp = 26

        # 🌡️ Temperature pattern
        temp = base_temp + 8*np.sin(2*np.pi*dates.dayofyear/365) + np.random.normal(0, 2, len(dates))

        # 🌧️ Rainfall pattern (monsoon effect)
        rainfall = np.random.choice(
            [0, 5, 10, 50, 100],
            len(dates),
            p=[0.6, 0.2, 0.1, 0.07, 0.03]
        )

        # 💧 Humidity variation
        humidity = 60 + 20*np.sin(2*np.pi*dates.dayofyear/365)

        df_city = pd.DataFrame({
            "Date": dates,
            "Temperature": temp,
            "Rainfall": rainfall,
            "Humidity": humidity,
            "City": city
        })

        data.append(df_city)

    df = pd.concat(data)

    df.to_csv("data/raw/climate.csv", index=False)

if __name__ == "__main__":
    generate()