import pandas as pd
df = pd.read_csv("../data/raw/dengue.csv")

kenya = df[df["Entity"]=="Kenya"]

kenya = kenya[["Year","cases"]]

kenya = kenya.rename(columns={
"Year":"year",
"cases":"dengue_cases"
})

kenya.to_csv("../data/processed/dengue_kenya.csv",index=False)





# load dataset
df = pd.read_csv("../data/raw/malaria.csv", skiprows=4)

# filter Kenya
kenya = df[df["Country Name"] == "Kenya"]

# drop unnecessary columns
kenya = kenya.drop(columns=["Country Code","Indicator Name","Indicator Code"])

# convert from wide format to long format
kenya = kenya.melt(
    id_vars=["Country Name"],
    var_name="year",
    value_name="malaria_incidence"
)

# remove empty rows
kenya = kenya.dropna()

# convert types
kenya["year"] = kenya["year"].astype(int)

# drop country column
kenya = kenya.drop(columns=["Country Name"])

# save cleaned dataset
kenya.to_csv("../data/processed/malaria_kenya.csv", index=False)

print(kenya.head())
print("success Arnold!!")
