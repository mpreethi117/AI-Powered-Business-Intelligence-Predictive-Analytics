
import pandas as pd
import os

# Project directory
project_path = r"C:\Users\Preethi M\Music\DATA ANALYST PROJECTS\PROJECT 3 - AI-Powered Business Intelligence & Predictive Analytics"

# Dataset directory
dataset_path = os.path.join(project_path, "DataSet")

# Read datasets
file1 = os.path.join(dataset_path, "Sheet 1-online_retail_2009_2010.csv")
file2 = os.path.join(dataset_path, "Sheet 2-online_retail_2010_2011.csv")

df1 = pd.read_csv(file1)
df2 = pd.read_csv(file2)

# Combine datasets
df = pd.concat([df1, df2], ignore_index=True)

print("Total Records:", len(df))

# Convert invoice date
df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    dayfirst=True,
    errors="coerce"
)

# Remove cancelled invoices
df["Invoice"] = df["Invoice"].astype(str)
df = df[~df["Invoice"].str.startswith("C")]

# Filter valid sales
df = df[
    (df["Quantity"] > 0) &
    (df["Price"] > 0) &
    (df["InvoiceDate"].notna())
].copy()

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Group by month
df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_revenue = (
    df.groupby("Month")["Revenue"]
    .sum()
    .reset_index()
)

monthly_revenue["Month"] = monthly_revenue["Month"].astype(str)

# Save dataset
output_path = os.path.join(
    os.path.dirname(__file__),
    "monthly_revenue_dataset.csv"
)

monthly_revenue.to_csv(output_path, index=False)

print("\nMonthly Revenue Dataset:")
print(monthly_revenue.to_string(index=False))

print("\nTotal Months:", len(monthly_revenue))
print("\nDataset saved at:", output_path)
print("\nML Dataset Preparation Completed!")
