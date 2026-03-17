import pandas as pd

# load monthly climate dataset
df = pd.read_csv("../data/processed/climate_monthly_kenya.csv")

# convert month column to datetime
df["month"] = pd.to_datetime(df["month"])

# extract year
df["year"] = df["month"].dt.year

# aggregate to yearly statistics
yearly = df.groupby(["region","year"]).agg({
    "temperature": "mean",
    "rainfall": "sum",
    "humidity": "mean",
    "wind_speed": "mean"
}).reset_index()

# save yearly dataset
yearly.to_csv("../data/processed/climate_yearly.csv", index=False)

print("Yearly climate dataset created:")
print(yearly.head())
