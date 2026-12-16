
import pandas as pd
import numpy as np

from sklearn.linear_model import LinearRegression, Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

import os

# File paths
folder_path = os.path.dirname(os.path.abspath(__file__))

input_file = os.path.join(folder_path, "monthly_revenue_dataset.csv")

output_file = os.path.join(folder_path, "improved_model_predictions.csv")

# Load dataset
df = pd.read_csv(input_file)

df["Month"] = pd.to_datetime(df["Month"])
df = df.sort_values("Month").reset_index(drop=True)

# Create time features
df["Month_Number"] = np.arange(1, len(df) + 1)

df["Month_Sin"] = np.sin(2 * np.pi * df["Month"].dt.month / 12)
df["Month_Cos"] = np.cos(2 * np.pi * df["Month"].dt.month / 12)

# Train and test split
train = df.iloc[:-5].copy()
test = df.iloc[-5:].copy()

X_train = train[["Month_Number"]]
X_test = test[["Month_Number"]]

y_train = train["Revenue"]
y_test = test["Revenue"]

# Model 1: Linear Regression
linear_model = LinearRegression()
linear_model.fit(X_train, y_train)

linear_predictions = linear_model.predict(X_test)

# Model 2: Ridge Regression with Seasonality
features = ["Month_Number", "Month_Sin", "Month_Cos"]

ridge_model = make_pipeline(
    StandardScaler(),
    Ridge(alpha=10)
)

ridge_model.fit(train[features], y_train)

ridge_predictions = ridge_model.predict(test[features])

# Model 3: Seasonal Naive Forecast
seasonal_predictions = []

for month in test["Month"]:
    previous_year_month = month - pd.DateOffset(years=1)

    previous_data = df[df["Month"] == previous_year_month]

    if not previous_data.empty:
        seasonal_predictions.append(
            previous_data["Revenue"].iloc[0]
        )
    else:
        seasonal_predictions.append(np.nan)

# Evaluate models
results = []

models = {
    "Linear Regression": linear_predictions,
    "Ridge Regression": ridge_predictions,
    "Seasonal Naive": np.array(seasonal_predictions)
}

for model_name, predictions in models.items():

    valid = ~np.isnan(predictions)

    actual = y_test.to_numpy()[valid]
    predicted = predictions[valid]

    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    r2 = r2_score(actual, predicted)

    results.append({
        "Model": model_name,
        "MAE": mae,
        "RMSE": rmse,
        "R2 Score": r2
    })

    print("\nMODEL:", model_name)
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("R2 Score:", round(r2, 4))

# Compare models
results_df = pd.DataFrame(results)

print("\nMODEL COMPARISON")
print(results_df.to_string(index=False))

# Select model with lowest MAE
best_model_name = results_df.loc[
    results_df["MAE"].idxmin(), "Model"
]

best_predictions = models[best_model_name]

# Save best model predictions
output_df = pd.DataFrame({
    "Month": test["Month"].dt.strftime("%Y-%m"),
    "Actual_Revenue": y_test.values,
    "Predicted_Revenue": best_predictions,
    "Selected_Model": best_model_name
})

output_df.to_csv(output_file, index=False)

print("\nBEST MODEL:", best_model_name)
print("\nBEST MODEL PREDICTIONS")
print(output_df.to_string(index=False))

print("\nImproved Model Completed!")
print("Predictions saved:", output_file)
