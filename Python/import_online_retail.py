
import pandas as pd
import os
import mysql.connector
from getpass import getpass

# ==================================================
# 1. PROJECT AND DATASET PATH
# ==================================================

project_path = r"C:\Users\Preethi M\Music\DATA ANALYST PROJECTS\PROJECT 3 - AI-Powered Business Intelligence & Predictive Analytics"

dataset_path = os.path.join(project_path, "DataSet")

file1 = os.path.join(dataset_path, "Sheet 1-online_retail_2009_2010.csv")
file2 = os.path.join(dataset_path, "Sheet 2-online_retail_2010_2011.csv")


# ==================================================
# 2. READ DATASETS
# ==================================================

df1 = pd.read_csv(file1)
df2 = pd.read_csv(file2)

print("\n========== DATASET INFORMATION ==========")
print("Sheet 1 Total Records:", len(df1))
print("Sheet 2 Total Records:", len(df2))
print("Sheet 1 Shape:", df1.shape)
print("Sheet 2 Shape:", df2.shape)
print("Columns:", df1.columns.tolist())


# ==================================================
# 3. MISSING VALUES ANALYSIS
# ==================================================

print("\n========== MISSING VALUES ==========")
print("\nSheet 1:")
print(df1.isnull().sum())

print("\nSheet 2:")
print(df2.isnull().sum())


# ==================================================
# 4. DUPLICATE RECORDS ANALYSIS
# ==================================================

print("\n========== DUPLICATE RECORDS ==========")
print("Sheet 1 Duplicates:", df1.duplicated().sum())
print("Sheet 2 Duplicates:", df2.duplicated().sum())


# ==================================================
# 5. QUANTITY AND PRICE ANALYSIS
# ==================================================

print("\n========== QUANTITY AND PRICE ANALYSIS ==========")

for name, data in [("Sheet 1", df1), ("Sheet 2", df2)]:
    print(f"\n{name}")
    print("Negative Quantity:", (data["Quantity"] < 0).sum())
    print("Zero Quantity:", (data["Quantity"] == 0).sum())
    print("Zero Price:", (data["Price"] == 0).sum())
    print("Negative Price:", (data["Price"] < 0).sum())


# ==================================================
# 6. UNIQUE VALUES ANALYSIS
# ==================================================

print("\n========== UNIQUE VALUES ANALYSIS ==========")

for name, data in [("Sheet 1", df1), ("Sheet 2", df2)]:
    print(f"\n{name}")
    print("Unique Countries:", data["Country"].nunique())
    print("Unique Customers:", data["Customer ID"].nunique())
    print("Unique Products:", data["StockCode"].nunique())


# ==================================================
# 7. SALES AND QUANTITY ANALYSIS
# ==================================================

print("\n========== SALES AND QUANTITY ANALYSIS ==========")

for name, data in [("Sheet 1", df1), ("Sheet 2", df2)]:
    print(f"\n{name}")
    print("Total Sales:", (data["Quantity"] * data["Price"]).sum())
    print("Total Quantity:", data["Quantity"].sum())
    print("Average Price:", data["Price"].mean())
    print("Average Quantity:", data["Quantity"].mean())


# ==================================================
# 8. TOP 5 COUNTRIES BY SALES
# ==================================================

print("\n========== TOP 5 COUNTRIES BY SALES ==========")

for name, data in [("Sheet 1", df1), ("Sheet 2", df2)]:
    country_sales = (
        data.assign(Sales=data["Quantity"] * data["Price"])
        .groupby("Country")["Sales"].sum()
        .sort_values(ascending=False)
        .head(5)
    )

    print(f"\nTop 5 Countries - {name}:")
    print(country_sales)


# ==================================================
# 9. TOP 10 PRODUCTS BY QUANTITY
# ==================================================

print("\n========== TOP 10 PRODUCTS BY QUANTITY ==========")

for name, data in [("Sheet 1", df1), ("Sheet 2", df2)]:
    print(f"\nTop 10 Products - {name}:")
    print(
        data.groupby("StockCode")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )


# ==================================================
# 10. TOP 10 PRODUCTS BY SALES
# ==================================================

print("\n========== TOP 10 PRODUCTS BY SALES ==========")

for name, data in [("Sheet 1", df1), ("Sheet 2", df2)]:
    product_sales = (
        data.assign(Sales=data["Quantity"] * data["Price"])
        .groupby("StockCode")["Sales"].sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print(f"\nTop 10 Products by Sales - {name}:")
    print(product_sales)


# ==================================================
# 11. DATE CONVERSION
# ==================================================

df1["InvoiceDate"] = pd.to_datetime(
    df1["InvoiceDate"], dayfirst=True, errors="coerce"
)

df2["InvoiceDate"] = pd.to_datetime(
    df2["InvoiceDate"], dayfirst=True, errors="coerce"
)


# ==================================================
# 12. MONTHLY SALES ANALYSIS
# ==================================================

print("\n========== MONTHLY SALES ANALYSIS ==========")

for name, data in [("Sheet 1", df1), ("Sheet 2", df2)]:
    monthly_sales = (
        data.assign(
            Month=data["InvoiceDate"].dt.to_period("M"),
            Sales=data["Quantity"] * data["Price"]
        )
        .groupby("Month")["Sales"].sum()
    )

    print(f"\nMonthly Sales - {name}:")
    print(monthly_sales)


# ==================================================
# 13. MONTHLY ORDERS ANALYSIS
# ==================================================

print("\n========== MONTHLY ORDERS ANALYSIS ==========")

for name, data in [("Sheet 1", df1), ("Sheet 2", df2)]:
    monthly_orders = (
        data.assign(Month=data["InvoiceDate"].dt.to_period("M"))
        .groupby("Month")["Invoice"].nunique()
    )

    print(f"\nMonthly Orders - {name}:")
    print(monthly_orders)


# ==================================================
# 14. TOP 10 CUSTOMERS BY SALES
# ==================================================

print("\n========== TOP 10 CUSTOMERS BY SALES ==========")

for name, data in [("Sheet 1", df1), ("Sheet 2", df2)]:
    customer_sales = (
        data.assign(Sales=data["Quantity"] * data["Price"])
        .groupby("Customer ID")["Sales"].sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print(f"\nTop 10 Customers - {name}:")
    print(customer_sales)


# ==================================================
# 15. NEW AND REPEAT CUSTOMERS ANALYSIS
# ==================================================

print("\n========== CUSTOMER ANALYSIS ==========")

for name, data in [("Sheet 1", df1), ("Sheet 2", df2)]:
    customer_orders = (
        data.dropna(subset=["Customer ID"])
        .groupby("Customer ID")["Invoice"].nunique()
    )

    repeat_customers = (customer_orders > 1).sum()
    new_customers = (customer_orders == 1).sum()

    print(f"\n{name}")
    print("Repeat Customers:", repeat_customers)
    print("New Customers:", new_customers)


# ==================================================
# 16. YEAR-WISE SALES ANALYSIS
# ==================================================

print("\n========== YEAR-WISE SALES ANALYSIS ==========")

for name, data in [("Sheet 1", df1), ("Sheet 2", df2)]:
    yearly_sales = (
        data.assign(
            Year=data["InvoiceDate"].dt.year,
            Sales=data["Quantity"] * data["Price"]
        )
        .groupby("Year")["Sales"].sum()
    )

    print(f"\nYear-wise Sales - {name}:")
    print(yearly_sales)


# ==================================================
# 17. COMBINE AND PREPARE DATASETS
# ==================================================

print("\n========== COMBINING DATASETS ==========")

df = pd.concat([df1, df2], ignore_index=True)

df = df.rename(columns={"Customer ID": "Customer_ID"})

df = df[
    [
        "Invoice",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "Price",
        "Customer_ID",
        "Country"
    ]
].copy()

# Prepare InvoiceDate
df["InvoiceDate"] = df["InvoiceDate"].dt.strftime(
    "%d-%m-%Y %H:%M"
)

# Prepare missing values
df["Description"] = df["Description"].fillna("Unknown")

df["Customer_ID"] = df["Customer_ID"].apply(
    lambda x: None if pd.isna(x) else str(int(float(x)))
)

# Prepare numeric columns
df["Quantity"] = pd.to_numeric(
    df["Quantity"], errors="coerce"
)

df["Price"] = pd.to_numeric(
    df["Price"], errors="coerce"
)

print("Sheet 1 Records:", len(df1))
print("Sheet 2 Records:", len(df2))
print("Combined Total Records:", len(df))
print("Columns:", df.columns.tolist())


# ==================================================
# 18. MYSQL CONNECTION
# ==================================================

connection = None
cursor = None

try:
    print("\n========== MYSQL CONNECTION ==========")

    password = getpass("Enter MySQL root password: ")

    connection = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password=password,
        database="online_retail_analytics",
        connection_timeout=30
    )

    cursor = connection.cursor()

    print("MySQL Connected Successfully!")


   
    # ==================================================
    # 19. CLEAR OLD DATA
    # ==================================================

    cursor.execute("TRUNCATE TABLE online_retail")
    print("Existing table records cleared.")


    # ==================================================
    # 20. INSERT DATA INTO MYSQL
    # ==================================================

    insert_query = """
        INSERT INTO online_retail
        (
            Invoice,
            StockCode,
            Description,
            Quantity,
            InvoiceDate,
            Price,
            Customer_ID,
            Country
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    batch_size = 5000
    total_records = len(df)

    for start in range(0, total_records, batch_size):

        batch_df = df.iloc[start:start + batch_size]

        records = []

        for row in batch_df.itertuples(index=False, name=None):

            invoice, stockcode, description, quantity, invoice_date, price, customer_id, country = row

            record = (
                None if pd.isna(invoice) else str(invoice),
                None if pd.isna(stockcode) else str(stockcode),
                None if pd.isna(description) else str(description),
                None if pd.isna(quantity) else int(quantity),
                None if pd.isna(invoice_date) else str(invoice_date),
                None if pd.isna(price) else float(price),
                None if pd.isna(customer_id) else str(customer_id),
                None if pd.isna(country) else str(country)
            )

            records.append(record)

        cursor.executemany(insert_query, records)
        connection.commit()

        imported = min(start + batch_size, total_records)

        print(f"Imported {imported} of {total_records} records")


    # ==================================================
    # 21. VERIFY MYSQL RECORDS
    # ==================================================

    print("\n========== IMPORT COMPLETED ==========")

    cursor.execute("SELECT COUNT(*) FROM online_retail")

    result = cursor.fetchone()

    print("Total Records in MySQL:", result[0])


except mysql.connector.Error as e:
    if connection is not None and connection.is_connected():
        connection.rollback()

    print("\nMYSQL ERROR:", e)

except Exception as e:
    if connection is not None and connection.is_connected():
        connection.rollback()

    print("\nPYTHON ERROR:", e)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()

    print("\nMySQL Connection Closed.")

