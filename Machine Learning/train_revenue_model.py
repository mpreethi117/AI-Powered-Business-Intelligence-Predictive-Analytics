
import pandas as pd
import os

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Dataset path
dataset_path = os.path.join(
    os.path.dirname(__file__),
    "monthly_revenue_dataset.csv"
)

# Load dataset
df = pd.read_csv(dataset_path)

# Convert month into date
df["Month"] = pd.to_datetime(df["Month"])

# Create time-based feature
df["Month_Number"] = range(1, len(df) + 1)

# Input and target
X = df[["Month_Number"]]
y = df["Revenue"]

# Time-based train-test split
X_train = X.iloc[:-5]
X_test = X.iloc[-5:]

y_train = y.iloc[:-5]
y_test = y.iloc[-5:]

# Train ML model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict test data
y_pred = model.predict(X_test)

# Model evaluation
mae = mean_absolute_error(y_test, y_pred)
rmse = mean_squared_error(y_test, y_pred) ** 0.5
r2 = r2_score(y_test, y_pred)

print("MACHINE LEARNING MODEL RESULTS")
print("--------------------------------")
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))

# Compare actual and predicted
comparison = pd.DataFrame({
    "Month": df["Month"].iloc[-5:].dt.strftime("%Y-%m"),
    "Actual_Revenue": y_test.values,
    "Predicted_Revenue": y_pred
})

print("\nACTUAL VS PREDICTED REVENUE")
print(comparison.to_string(index=False))

# Save predictions
output_path = os.path.join(
    os.path.dirname(__file__),
    "revenue_model_predictions.csv"
)

comparison.to_csv(output_path, index=False)

print("\nPredictions saved successfully!")
print(output_path)
