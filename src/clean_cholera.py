import pandas as pd

df = pd.read_csv("../data/raw/cholera.csv")

# keep Kenya only
kenya = df[df["Country"] == "Kenya"]

# select correct columns
kenya = kenya[["Year","Total_Cases"]]

# rename columns
kenya = kenya.rename(columns={
    "Year":"year",
    "Total_Cases":"cholera_cases"
})

# save cleaned dataset
kenya.to_csv("../data/processed/cholera_yearly.csv", index=False)

print(kenya.head())
