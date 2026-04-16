import pandas as pd

def process():

    df = pd.read_csv("data/raw/climate.csv")

    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df = df.dropna().copy()

    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month

    # Season logic
    def season(m):
        if m in [12,1,2]:
            return "Winter"
        elif m in [3,4,5]:
            return "Summer"
        elif m in [6,7,8,9]:
            return "Monsoon"
        else:
            return "Autumn"

    df['Season'] = df['Month'].apply(season)

    df.to_csv("data/processed/data.csv", index=False)

    return df