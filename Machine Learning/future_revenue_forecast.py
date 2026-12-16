
import pandas as pd
import os

from sklearn.linear_model import LinearRegression

# Current folder
folder_path = os.path.dirname(__file__)

# Load monthly revenue dataset
dataset_path = os.path.join(
    folder_path,
    "monthly_revenue_dataset.csv"
)

df = pd.read_csv(dataset_path)

# Create month number
df["Month_Number"] = range(1, len(df) + 1)

# Input and target
X = df[["Month_Number"]]
y = df["Revenue"]

# Train model using all available data
model = LinearRegression()
model.fit(X, y)

# Predict next 3 months
future_months = [len(df) + 1, len(df) + 2, len(df) + 3]

future_data = pd.DataFrame({
    "Month_Number": future_months
})

predictions = model.predict(future_data)

# Create future month labels
last_month = pd.Period(df["Month"].iloc[-1], freq="M")

future_labels = [
    str(last_month + i) for i in range(1, 4)
]

# Prepare forecast results
forecast = pd.DataFrame({
    "Month": future_labels,
    "Predicted_Revenue": predictions.round(2)
})

print("FUTURE REVENUE FORECAST")
print("-----------------------")
print(forecast.to_string(index=False))

# Save forecast
output_path = os.path.join(
    folder_path,
    "future_revenue_forecast.csv"
)

forecast.to_csv(output_path, index=False)

print("\nForecast saved successfully!")
print(output_path)
