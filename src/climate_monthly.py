import pandas as pd

# load merged climate dataset
df = pd.read_csv("../data/processed/climate_kenya.csv")

# convert date column
df["date"] = pd.to_datetime(df["date"])

# extract month
df["month"] = df["date"].dt.to_period("M")

# aggregate climate variables
monthly = df.groupby(["region","month"]).agg({
    "temperature":"mean",
    "rainfall":"sum",
    "humidity":"mean",
    "wind_speed":"mean"
}).reset_index()

# convert period → datetime
monthly["month"] = monthly["month"].astype(str)

# save dataset
monthly.to_csv("../data/processed/climate_monthly_kenya.csv",index=False)

print("Monthly climate dataset created!")
print(monthly.head())
