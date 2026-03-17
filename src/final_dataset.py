import pandas as pd

# load datasets
climate = pd.read_csv("../data/processed/climate_yearly.csv")
malaria = pd.read_csv("../data/processed/malaria_kenya.csv")
dengue = pd.read_csv("../data/processed/dengue_kenya.csv")
cholera = pd.read_csv("../data/processed/cholera_yearly.csv")
disasters = pd.read_csv("../data/processed/disasters_kenya.csv")

# merge datasets on year
df = climate.merge(malaria, on="year", how="left")
df = df.merge(dengue, on="year", how="left")
df = df.merge(cholera, on="year", how="left")
df = df.merge(disasters, on="year", how="left")

# replace missing values with 0
df = df.fillna(0)

# save final dataset
df.to_csv("../data/processed/final_dataset.csv", index=False)

print("Final dataset created successfully")
print("Congratulations dear Arnold")
print(df.head())
