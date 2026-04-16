import numpy as np
import statsmodels.api as sm
from sklearn.linear_model import LinearRegression

def trend(df):

    yearly = df.groupby("Year")["Temperature"].mean().reset_index()

    # 🚨 FIX: prevent empty crash
    if yearly.empty or len(yearly) < 2:
        return yearly, None

    X = sm.add_constant(yearly["Year"])
    y = yearly["Temperature"]

    model = sm.OLS(y, X).fit()

    return yearly, model


def anomalies(df):

    df = df.copy()

    mean = df["Temperature"].mean()
    std = df["Temperature"].std()

    if std == 0 or np.isnan(std):
        df["Z"] = 0
    else:
        df["Z"] = (df["Temperature"] - mean) / std

    return df[df["Z"].abs() > 2]


def forecast(df):

    yearly = df.groupby("Year")["Temperature"].mean().reset_index()

    X = yearly[["Year"]]
    y = yearly["Temperature"]

    model = LinearRegression()
    model.fit(X, y)

    last_year = yearly["Year"].max()

    future = np.arange(last_year + 1, last_year + 11).reshape(-1, 1)
    pred = model.predict(future)

    return future, pred