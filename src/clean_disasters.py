import pandas as pd

# load dataset
df = pd.read_csv("../data/raw/disasters.csv")

# clean column names
df.columns = df.columns.str.strip()

# keep Kenya only
df = df[df["Country"] == "Kenya"]

# keep needed columns
df = df[["Start Year", "Disaster Type"]]

# rename column
df = df.rename(columns={"Start Year": "year"})

# create disaster indicators
df["flood"] = (df["Disaster Type"] == "Flood").astype(int)
df["drought"] = (df["Disaster Type"] == "Drought").astype(int)
df["storm"] = (df["Disaster Type"] == "Storm").astype(int)

# aggregate by year
yearly = df.groupby("year")[["flood", "drought", "storm"]].sum().reset_index()

# save cleaned dataset
yearly.to_csv("../data/processed/disasters_kenya.csv", index=False)

print(yearly.head())
