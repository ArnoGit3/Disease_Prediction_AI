import pandas as pd
from sklearn.ensemble import RandomForestRegressor

# load dataset
df = pd.read_csv("../data/processed/final_dataset.csv")

# sort and create lag features
df = df.sort_values("year")
df["rainfall_lag1"] = df["rainfall"].shift(1)
df["temperature_lag1"] = df["temperature"].shift(1)
df["humidity_lag1"] = df["humidity"].shift(1)

df = df.dropna()

# train model
X = df.drop(columns=["year","region","malaria_incidence"])
y = df["malaria_incidence"]

model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X, y)

# hypothetical 2025 climate conditions
future_data = pd.DataFrame({
    "temperature":[24],
    "rainfall":[950],
    "humidity":[70],
    "wind_speed":[2],
    "dengue_cases":[0],
    "cholera_cases":[0],
    "flood":[1],
    "drought":[0],
    "storm":[0],
    "rainfall_lag1":[900],
    "temperature_lag1":[23],
    "humidity_lag1":[68]
})


prediction = model.predict(future_data)

print("\nPredicted Malaria Incidence for 2025:")
print(prediction[0])
