import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

# load dataset
df = pd.read_csv("../data/processed/final_dataset.csv")


# sort by year (important for lagging)
df = df.sort_values("year")

# create lagged climate variables
df["rainfall_lag1"] = df["rainfall"].shift(1)
df["temperature_lag1"] = df["temperature"].shift(1)
df["humidity_lag1"] = df["humidity"].shift(1)

# remove first row (because lag = NaN)
df = df.dropna()

print("Dataset with lag features:")
print(df.head())
print("Dataset preview:")
print(df.head())

# define features and target
X = df.drop(columns=["year","region","malaria_incidence"])
y = df["malaria_incidence"]


# split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# create model
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

# train model
model.fit(X_train, y_train)

# predictions
predictions = model.predict(X_test)

# evaluation
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nModel Performance")
print("MSE:", mse)
print("R2 Score:", r2)

# plot prediction vs actual
plt.scatter(y_test, predictions)
plt.xlabel("Actual Malaria Cases")
plt.ylabel("Predicted Malaria Cases")
plt.title("Prediction vs Actual")
plt.show()
