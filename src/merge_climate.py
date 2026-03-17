import pandas as pd


# --------------------------------
# Load datasets
# --------------------------------

nairobi = pd.read_csv("../data/raw/climate_nairobi.csv", skiprows=12)
mombasa = pd.read_csv("../data/raw/climate_mombasa.csv", skiprows=12)
kisumu = pd.read_csv("../data/raw/climate_kisumu.csv", skiprows=12)
eldoret = pd.read_csv("../data/raw/climate_eldoret.csv", skiprows=12)
garissa = pd.read_csv("../data/raw/climate_garissa.csv", skiprows=12)


# --------------------------------
# Create date using YEAR + DOY
# --------------------------------

def create_date(df):

    df["date"] = pd.to_datetime(df["YEAR"], format="%Y") + pd.to_timedelta(df["DOY"] - 1, unit="D")

    return df


nairobi = create_date(nairobi)
mombasa = create_date(mombasa)
kisumu = create_date(kisumu)
eldoret = create_date(eldoret)
garissa = create_date(garissa)


# --------------------------------
# Rename climate columns
# --------------------------------

def rename_columns(df):

    return df.rename(columns={
        "T2M": "temperature",
        "PRECTOTCORR": "rainfall",
        "RH2M": "humidity",
        "WS2M": "wind_speed"
    })


nairobi = rename_columns(nairobi)
mombasa = rename_columns(mombasa)
kisumu = rename_columns(kisumu)
eldoret = rename_columns(eldoret)
garissa = rename_columns(garissa)


# --------------------------------
# Add region column
# --------------------------------

nairobi["region"] = "Nairobi"
mombasa["region"] = "Mombasa"
kisumu["region"] = "Kisumu"
eldoret["region"] = "Eldoret"
garissa["region"] = "Garissa"


# --------------------------------
# Select relevant columns
# --------------------------------

columns = ["date", "temperature", "rainfall", "humidity", "wind_speed", "region"]

nairobi = nairobi[columns]
mombasa = mombasa[columns]
kisumu = kisumu[columns]
eldoret = eldoret[columns]
garissa = garissa[columns]


# --------------------------------
# Merge datasets
# --------------------------------

climate_data = pd.concat([
    nairobi,
    mombasa,
    kisumu,
    eldoret,
    garissa
])


# --------------------------------
# Sort dataset
# --------------------------------

climate_data = climate_data.sort_values(by=["region","date"])


# --------------------------------
# Save dataset
# --------------------------------

climate_data.to_csv("../data/processed/climate_kenya.csv", index=False)


# --------------------------------
# Output message
# --------------------------------

print("Climate dataset created successfully")
print("Dataset size:", climate_data.shape)
print(climate_data.head())
