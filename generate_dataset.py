"""Creates flights_raw.csv: a SYNTHETIC (made-up) flight price dataset.
Airline names are invented and prices are not real. Errors are added on
purpose so that the notebook has something to clean."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N = 600

routes = {"Lahore-Karachi": 22000, "Islamabad-Karachi": 24000,
          "Lahore-Islamabad": 14000, "Karachi-Quetta": 18000,
          "Lahore-Dubai": 58000}
airlines = {"SkyPak": 1.15, "BlueWing": 1.00, "GreenJet": 0.92, "CityHop": 0.82}
month_factor = {1: .95, 2: .90, 3: 1.05, 4: 1.00, 5: 1.02, 6: 1.18,
                7: 1.20, 8: 1.08, 9: .92, 10: .95, 11: 1.00, 12: 1.22}

dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, N), unit="D")
df = pd.DataFrame({
    "route": rng.choice(list(routes), N),
    "airline": rng.choice(list(airlines), N),
    "date": dates,
    "days_before_departure": rng.integers(1, 61, N),
})
price = (df["route"].map(routes) * df["airline"].map(airlines)
         * df["date"].dt.month.map(month_factor)
         * np.where(df["date"].dt.dayofweek.isin([4, 5, 6]), 1.08, 1.0)
         * (1 + 0.45 * np.exp(-df["days_before_departure"] / 10))
         * rng.normal(1, 0.07, N))
df["price"] = (price / 100).round().astype(int) * 100

# ---- add realistic mess ----
raw = df.astype({"date": object, "price": object}).copy()
raw["date"] = df["date"].dt.strftime("%Y-%m-%d")
idx = rng.permutation(N)
raw.loc[idx[:90], "date"] = df.loc[idx[:90], "date"].dt.strftime("%d/%m/%Y")
raw.loc[idx[90:150], "airline"] = raw.loc[idx[90:150], "airline"].str.upper()
raw.loc[idx[150:190], "airline"] = " " + raw.loc[idx[150:190], "airline"].str.lower() + " "
raw.loc[idx[190:240], "route"] = raw.loc[idx[190:240], "route"].str.replace("-", " - ").str.lower()
raw.loc[idx[240:310], "price"] = df.loc[idx[240:310], "price"].map(lambda p: f"PKR {p:,}")
raw.loc[idx[310:328], "price"] = np.nan
raw.loc[idx[328:336], "airline"] = np.nan
raw.loc[idx[336:342], "price"] = df.loc[idx[336:342], "price"] * 10
raw = pd.concat([raw, raw.sample(15, random_state=1)]).sample(frac=1, random_state=2)
raw = raw[["route", "airline", "date", "days_before_departure", "price"]]
raw.to_csv("flights_raw.csv", index=False)
print("Saved flights_raw.csv with", len(raw), "rows")
