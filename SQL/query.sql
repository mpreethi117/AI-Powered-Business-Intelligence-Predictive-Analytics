
-- =====================================================
-- PROJECT 3: AI-POWERED BUSINESS INTELLIGENCE
-- AND PREDICTIVE ANALYTICS
-- DATABASE: ONLINE RETAIL ANALYTICS
-- =====================================================


-- =====================================================
-- SECTION 1: DATABASE AND TABLE CREATION
-- =====================================================

CREATE DATABASE IF NOT EXISTS online_retail_analytics;

USE online_retail_analytics;

CREATE TABLE IF NOT EXISTS online_retail (
    Invoice       VARCHAR(20),
    StockCode     VARCHAR(20),
    Description   TEXT,
    Quantity      INT,
    InvoiceDate   VARCHAR(30),
    Price         DECIMAL(12,4),
    Customer_ID   VARCHAR(20),
    Country       VARCHAR(100)
);

-- Check Table Structure
DESCRIBE online_retail;


-- =====================================================
-- SECTION 2: DATA VALIDATION AND CLEANING
-- =====================================================

-- 1. Total Records
SELECT
    COUNT(*) AS Total_Records
FROM online_retail;


-- 2. Check Missing Values
SELECT
    SUM(Invoice IS NULL) AS Missing_Invoice,
    SUM(StockCode IS NULL) AS Missing_StockCode,
    SUM(Description IS NULL) AS Missing_Description,
    SUM(Quantity IS NULL) AS Missing_Quantity,
    SUM(InvoiceDate IS NULL) AS Missing_InvoiceDate,
    SUM(Price IS NULL) AS Missing_Price,
    SUM(Customer_ID IS NULL) AS Missing_Customer_ID,
    SUM(Country IS NULL) AS Missing_Country
FROM online_retail;


-- 3. Check Repeated Invoice-Product-Customer Combinations
SELECT
    Invoice,
    StockCode,
    Customer_ID,
    COUNT(*) AS Duplicate_Count
FROM online_retail
GROUP BY
    Invoice,
    StockCode,
    Customer_ID
HAVING COUNT(*) > 1
LIMIT 10;


-- 4. Check Negative Quantity
SELECT
    COUNT(*) AS Negative_Quantity
FROM online_retail
WHERE Quantity < 0;


-- 5. Check Zero Price
SELECT
    COUNT(*) AS Zero_Price
FROM online_retail
WHERE Price = 0;


-- 6. Total Countries
SELECT
    COUNT(DISTINCT Country) AS Total_Countries
FROM online_retail;


-- 7. Cancelled Invoices
SELECT
    COUNT(DISTINCT Invoice) AS Cancelled_Invoices
FROM online_retail
WHERE Invoice LIKE 'C%';


-- =====================================================
-- SECTION 3: SALES AND REVENUE ANALYSIS
-- =====================================================

-- 1. Total Sales
SELECT
    ROUND(SUM(Quantity * Price), 2) AS Total_Sales
FROM online_retail
WHERE Quantity > 0
  AND Price > 0;


-- 2. Total Quantity Sold
SELECT
    SUM(Quantity) AS Total_Quantity_Sold
FROM online_retail
WHERE Quantity > 0;


-- 3. Total Orders
SELECT
    COUNT(DISTINCT Invoice) AS Total_Orders
FROM online_retail
WHERE Invoice NOT LIKE 'C%';


-- 4. Average Order Value
SELECT
    ROUND(
        SUM(Quantity * Price) / COUNT(DISTINCT Invoice),
        2
    ) AS Average_Order_Value
FROM online_retail
WHERE Quantity > 0
  AND Price > 0
  AND Invoice NOT LIKE 'C%';


-- 5. Year-wise Revenue
SELECT
    YEAR(
        STR_TO_DATE(InvoiceDate, '%d-%m-%Y %H:%i')
    ) AS Sales_Year,
    ROUND(SUM(Quantity * Price), 2) AS Total_Revenue
FROM online_retail
WHERE Quantity > 0
  AND Price > 0
GROUP BY Sales_Year
ORDER BY Sales_Year;


-- 6. Top 10 Countries by Revenue
SELECT
    Country,
    ROUND(SUM(Quantity * Price), 2) AS Total_Revenue
FROM online_retail
WHERE Quantity > 0
  AND Price > 0
GROUP BY Country
ORDER BY Total_Revenue DESC
LIMIT 10;


-- 7. Monthly Revenue
SELECT
    DATE_FORMAT(
        STR_TO_DATE(InvoiceDate, '%d-%m-%Y %H:%i'),
        '%Y-%m'
    ) AS Sales_Month,
    ROUND(SUM(Quantity * Price), 2) AS Monthly_Revenue
FROM online_retail
WHERE Quantity > 0
  AND Price > 0
GROUP BY Sales_Month
ORDER BY Sales_Month;


-- =====================================================
-- SECTION 4: PRODUCT AND COUNTRY ANALYSIS
-- =====================================================

-- 1. Top 10 Products by Revenue
SELECT
    StockCode,
    MAX(Description) AS Product_Name,
    ROUND(SUM(Quantity * Price), 2) AS Total_Revenue
FROM online_retail
WHERE Quantity > 0
  AND Price > 0
GROUP BY StockCode
ORDER BY Total_Revenue DESC
LIMIT 10;


-- 2. Top 10 Products by Quantity
SELECT
    StockCode,
    MAX(Description) AS Product_Name,
    SUM(Quantity) AS Total_Quantity
FROM online_retail
WHERE Quantity > 0
GROUP BY StockCode
ORDER BY Total_Quantity DESC
LIMIT 10;


-- 3. Top 10 Countries by Orders
SELECT
    Country,
    COUNT(DISTINCT Invoice) AS Total_Orders
FROM online_retail
WHERE Invoice NOT LIKE 'C%'
GROUP BY Country
ORDER BY Total_Orders DESC
LIMIT 10;


-- 4. Country-wise Average Order Value
SELECT
    Country,
    ROUND(
        SUM(Quantity * Price) / COUNT(DISTINCT Invoice),
        2
    ) AS Average_Order_Value
FROM online_retail
WHERE Quantity > 0
  AND Price > 0
  AND Invoice NOT LIKE 'C%'
GROUP BY Country
ORDER BY Average_Order_Value DESC
LIMIT 10;


-- 5. Total Unique Products
SELECT
    COUNT(DISTINCT StockCode) AS Total_Products
FROM online_retail
WHERE StockCode IS NOT NULL;


-- 6. Country-wise Quantity Sold
SELECT
    Country,
    SUM(Quantity) AS Total_Quantity
FROM online_retail
WHERE Quantity > 0
GROUP BY Country
ORDER BY Total_Quantity DESC
LIMIT 10;


-- =====================================================
-- SECTION 5: CUSTOMER AND ORDER ANALYSIS
-- =====================================================

-- 1. Total Unique Customers
SELECT
    COUNT(DISTINCT Customer_ID) AS Total_Customers
FROM online_retail
WHERE Customer_ID IS NOT NULL;


-- 2. Top 10 Customers by Revenue
SELECT
    Customer_ID,
    ROUND(SUM(Quantity * Price), 2) AS Total_Revenue
FROM online_retail
WHERE Customer_ID IS NOT NULL
  AND Quantity > 0
  AND Price > 0
GROUP BY Customer_ID
ORDER BY Total_Revenue DESC
LIMIT 10;


-- 3. Top 10 Customers by Number of Orders
SELECT
    Customer_ID,
    COUNT(DISTINCT Invoice) AS Total_Orders
FROM online_retail
WHERE Customer_ID IS NOT NULL
  AND Invoice NOT LIKE 'C%'
GROUP BY Customer_ID
ORDER BY Total_Orders DESC
LIMIT 10;


-- 4. Repeat Customers
SELECT
    COUNT(*) AS Repeat_Customers
FROM (
    SELECT
        Customer_ID
    FROM online_retail
    WHERE Customer_ID IS NOT NULL
      AND Invoice NOT LIKE 'C%'
    GROUP BY Customer_ID
    HAVING COUNT(DISTINCT Invoice) > 1
) AS customer_orders;


-- 5. One-Time Customers
SELECT
    COUNT(*) AS One_Time_Customers
FROM (
    SELECT
        Customer_ID
    FROM online_retail
    WHERE Customer_ID IS NOT NULL
      AND Invoice NOT LIKE 'C%'
    GROUP BY Customer_ID
    HAVING COUNT(DISTINCT Invoice) = 1
) AS customer_orders;


-- 6. Average Items Quantity Per Order
SELECT
    ROUND(
        SUM(Quantity) / COUNT(DISTINCT Invoice),
        2
    ) AS Average_Items_Per_Order
FROM online_retail
WHERE Quantity > 0
  AND Price > 0
  AND Invoice NOT LIKE 'C%';


-- =====================================================
-- SECTION 6: MONTHLY AND QUARTERLY TREND ANALYSIS
-- =====================================================

-- 1. Monthly Sales Revenue
SELECT
    DATE_FORMAT(
        STR_TO_DATE(InvoiceDate, '%d-%m-%Y %H:%i'),
        '%Y-%m'
    ) AS Sales_Month,
    ROUND(SUM(Quantity * Price), 2) AS Monthly_Revenue
FROM online_retail
WHERE Quantity > 0
  AND Price > 0
GROUP BY Sales_Month
ORDER BY Sales_Month;


-- 2. Monthly Order Count
SELECT
    DATE_FORMAT(
        STR_TO_DATE(InvoiceDate, '%d-%m-%Y %H:%i'),
        '%Y-%m'
    ) AS Sales_Month,
    COUNT(DISTINCT Invoice) AS Total_Orders
FROM online_retail
WHERE Quantity > 0
  AND Invoice NOT LIKE 'C%'
GROUP BY Sales_Month
ORDER BY Sales_Month;


-- 3. Monthly Quantity Sold
SELECT
    DATE_FORMAT(
        STR_TO_DATE(InvoiceDate, '%d-%m-%Y %H:%i'),
        '%Y-%m'
    ) AS Sales_Month,
    SUM(Quantity) AS Total_Quantity
FROM online_retail
WHERE Quantity > 0
GROUP BY Sales_Month
ORDER BY Sales_Month;


-- 4. Quarterly Revenue
SELECT
    YEAR(
        STR_TO_DATE(InvoiceDate, '%d-%m-%Y %H:%i')
    ) AS Sales_Year,
    QUARTER(
        STR_TO_DATE(InvoiceDate, '%d-%m-%Y %H:%i')
    ) AS Sales_Quarter,
    ROUND(SUM(Quantity * Price), 2) AS Quarterly_Revenue
FROM online_retail
WHERE Quantity > 0
  AND Price > 0
GROUP BY
    Sales_Year,
    Sales_Quarter
ORDER BY
    Sales_Year,
    Sales_Quarter;


-- =====================================================
-- SECTION 7: CANCELLATION AND REVENUE GROWTH ANALYSIS
-- =====================================================

-- 1. Cancellation Rate
SELECT
    COUNT(DISTINCT CASE
        WHEN Invoice LIKE 'C%' THEN Invoice
    END) AS Cancelled_Orders,

    COUNT(DISTINCT Invoice) AS Total_Invoices,

    ROUND(
        COUNT(DISTINCT CASE
            WHEN Invoice LIKE 'C%' THEN Invoice
        END) * 100.0 /
        NULLIF(COUNT(DISTINCT Invoice), 0),
        2
    ) AS Cancellation_Rate_Percentage
FROM online_retail;


-- 2. Year-wise Revenue Growth
SELECT
    Sales_Year,
    Total_Revenue,
    ROUND(
        (
            Total_Revenue -
            LAG(Total_Revenue) OVER (ORDER BY Sales_Year)
        ) * 100.0 /
        NULLIF(
            LAG(Total_Revenue) OVER (ORDER BY Sales_Year),
            0
        ),
        2
    ) AS Revenue_Growth_Percentage
FROM (
    SELECT
        YEAR(
            STR_TO_DATE(InvoiceDate, '%d-%m-%Y %H:%i')
        ) AS Sales_Year,
        ROUND(SUM(Quantity * Price), 2) AS Total_Revenue
    FROM online_retail
    WHERE Quantity > 0
      AND Price > 0
    GROUP BY Sales_Year
) AS yearly_sales
ORDER BY Sales_Year;


-- =====================================================
-- END OF SQL ANALYSIS
-- =====================================================
