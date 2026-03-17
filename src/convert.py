import pandas as pd

df = pd.read_excel("../data/raw/cholera.xlsx")

df.to_csv("../data/raw/cholera.csv", index=False)

print("Conversion complete")
