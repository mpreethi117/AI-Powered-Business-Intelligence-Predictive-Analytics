
import pandas as pd
import numpy as np
import os

# Project folder
folder_path = os.path.dirname(os.path.abspath(__file__))

# Load monthly revenue dataset
file_path = os.path.join(folder_path, "monthly_revenue_dataset.csv")

df = pd.read_csv(file_path)

df["Month"] = pd.to_datetime(df["Month"])
df = df.sort_values("Month").reset_index(drop=True)

# Forecast next 3 months using Seasonal Naive
forecast_results = []

for i in range(1, 4):

    last_month = df["Month"].max()

    future_month = last_month + pd.DateOffset(months=i)

    previous_year_month = future_month - pd.DateOffset(years=1)

    previous_data = df[
        df["Month"] == previous_year_month
    ]

    if not previous_data.empty:

        predicted_revenue = previous_data["Revenue"].iloc[0]

    else:

        predicted_revenue = np.nan

    forecast_results.append({
        "Month": future_month.strftime("%Y-%m"),
        "Predicted_Revenue": predicted_revenue,
        "Forecast_Method": "Seasonal Naive"
    })

# Convert to DataFrame
forecast_df = pd.DataFrame(forecast_results)

# Save forecast
output_path = os.path.join(
    folder_path,
    "final_revenue_forecast.csv"
)

forecast_df.to_csv(output_path, index=False)

print("\nFINAL 3 MONTH REVENUE FORECAST")
print(forecast_df.to_string(index=False))

print("\nForecast saved successfully!")
print("File:", output_path)

