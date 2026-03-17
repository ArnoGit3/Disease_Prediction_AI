import pandas as pd

df = pd.read_csv("../data/raw/Cholera.csv")

# keep Kenya only
df = df[df["Country"] == "Kenya"]

# convert date
df["From"] = pd.to_datetime(df["From"])

# extract year
df["year"] = df["From"].dt.year

# aggregate yearly
yearly = df.groupby("year").agg({
    "Cases":"sum",
    "Deaths":"sum"
}).reset_index()

yearly = yearly.rename(columns={
    "Cases":"cholera_cases",
    "Deaths":"cholera_deaths"
})

yearly.to_csv("../data/processed/cholera_yearly.csv",index=False)

print(yearly.head())
