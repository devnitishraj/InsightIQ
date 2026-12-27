-- InsightIQ SQL Analytics
-- Author: Nitish Raj
-- Database: SQLite
-- Project: ReadyNest Corp Internship

-- ==================================================
-- 01 - Business KPI Analysis
-- ==================================================

SELECT
    COUNT(*) AS Total_Records,

    ROUND(SUM(Sales), 2) AS Total_Revenue,

    ROUND(SUM(Profit), 2) AS Total_Profit,

    COUNT(DISTINCT "Order ID") AS Total_Orders,

    COUNT(DISTINCT "Customer ID") AS Total_Customers,

    COUNT(DISTINCT "Product ID") AS Total_Products,

    SUM(Quantity) AS Total_Units_Sold,

    ROUND(
        SUM(Profit) * 100.0 /
        NULLIF(SUM(Sales), 0), 2
    ) AS Profit_Margin_Pct,

    ROUND(
        SUM(Sales) /
        NULLIF(COUNT(DISTINCT "Order ID"), 0), 2
    ) AS Average_Order_Value,

    ROUND(AVG(Discount) * 100, 2)
        AS Average_Discount_Pct

FROM sales;

-- ==================================================
-- 02 - Category Analysis
-- ==================================================

SELECT
    Category,

    ROUND(SUM(Sales), 2) AS Total_Sales,

    ROUND(SUM(Profit), 2) AS Total_Profit,

    COUNT(DISTINCT "Order ID") AS Total_Orders,

    SUM(Quantity) AS Units_Sold,

    ROUND(
        SUM(Profit) * 100.0 /
        NULLIF(SUM(Sales), 0), 2
    ) AS Profit_Margin_Pct,

    ROUND(
        SUM(Sales) * 100.0 /
        (SELECT SUM(Sales) FROM sales), 2
    ) AS Revenue_Share_Pct

FROM sales

GROUP BY Category

ORDER BY Total_Sales DESC;

-- ==================================================
-- 03 - Regional Analysis
-- ==================================================

SELECT
    Region,

    ROUND(SUM(Sales), 2) AS Total_Sales,

    ROUND(SUM(Profit), 2) AS Total_Profit,

    COUNT(DISTINCT "Order ID") AS Total_Orders,

    COUNT(DISTINCT "Customer ID") AS Unique_Customers,

    SUM(Quantity) AS Units_Sold,

    ROUND(
        SUM(Profit) * 100.0 /
        NULLIF(SUM(Sales), 0), 2
    ) AS Profit_Margin_Pct,

    ROUND(
        SUM(Sales) * 100.0 /
        (SELECT SUM(Sales) FROM sales), 2
    ) AS Revenue_Share_Pct,

    ROUND(
        SUM(Sales) /
        NULLIF(COUNT(DISTINCT "Order ID"), 0), 2
    ) AS Average_Order_Value

FROM sales

GROUP BY Region

ORDER BY Total_Sales DESC;

-- ==================================================
-- 04 - Customer Segment Analysis
-- ==================================================

SELECT
    Segment,

    ROUND(SUM(Sales), 2) AS Total_Sales,

    ROUND(SUM(Profit), 2) AS Total_Profit,

    COUNT(DISTINCT "Order ID") AS Total_Orders,

    COUNT(DISTINCT "Customer ID") AS Unique_Customers,

    SUM(Quantity) AS Units_Sold,

    ROUND(
        SUM(Profit) * 100.0 /
        NULLIF(SUM(Sales), 0), 2
    ) AS Profit_Margin_Pct,

    ROUND(
        SUM(Sales) * 100.0 /
        (SELECT SUM(Sales) FROM sales), 2
    ) AS Revenue_Share_Pct,

    ROUND(
        SUM(Sales) /
        NULLIF(COUNT(DISTINCT "Order ID"), 0), 2
    ) AS Average_Order_Value,

    ROUND(
        SUM(Sales) /
        NULLIF(COUNT(DISTINCT "Customer ID"), 0), 2
    ) AS Revenue_Per_Customer

FROM sales

GROUP BY Segment

ORDER BY Total_Sales DESC;

-- ==================================================
-- 05 - Monthly Sales Analysis
-- ==================================================

WITH Monthly_Summary AS (

    SELECT
        Year_Month,

        SUM(Sales) AS Total_Sales,

        SUM(Profit) AS Total_Profit,

        COUNT(DISTINCT "Order ID") AS Total_Orders,

        SUM(Quantity) AS Units_Sold

    FROM sales

    GROUP BY Year_Month
),

Monthly_Growth AS (

    SELECT
        *,

        LAG(Total_Sales) OVER (
            ORDER BY Year_Month
        ) AS Previous_Month_Sales

    FROM Monthly_Summary
)

SELECT
    Year_Month,

    ROUND(Total_Sales, 2) AS Total_Sales,

    ROUND(Total_Profit, 2) AS Total_Profit,

    Total_Orders,

    Units_Sold,

    ROUND(
        Total_Profit * 100.0 /
        NULLIF(Total_Sales, 0), 2
    ) AS Profit_Margin_Pct,

    ROUND(
        (Total_Sales - Previous_Month_Sales)
        * 100.0 /
        NULLIF(Previous_Month_Sales, 0), 2
    ) AS MoM_Growth_Pct

FROM Monthly_Growth

ORDER BY Year_Month;

-- ==================================================
-- 06 - Discount Profitability Analysis
-- ==================================================

SELECT
    Discount_Group,

    COUNT(*) AS Total_Records,

    ROUND(SUM(Sales), 2) AS Total_Sales,

    ROUND(SUM(Profit), 2) AS Total_Profit,

    ROUND(
        AVG(Discount) * 100, 2
    ) AS Average_Discount_Pct,

    SUM(
        CASE
            WHEN Profit < 0 THEN 1
            ELSE 0
        END
    ) AS Loss_Making_Records,

    ROUND(
        SUM(Profit) * 100.0 /
        NULLIF(SUM(Sales), 0), 2
    ) AS Profit_Margin_Pct,

    ROUND(
        SUM(
            CASE
                WHEN Profit < 0 THEN 1
                ELSE 0
            END
        ) * 100.0 /
        COUNT(*), 2
    ) AS Loss_Rate_Pct

FROM sales

GROUP BY Discount_Group

ORDER BY
    CASE Discount_Group
        WHEN 'No Discount' THEN 1
        WHEN 'Low Discount' THEN 2
        WHEN 'Moderate Discount' THEN 3
        WHEN 'High Discount' THEN 4
        WHEN 'Very High Discount' THEN 5
        ELSE 6
    END;

-- ==================================================
-- 07 - Data Validation
-- ==================================================

SELECT
    COUNT(*) AS Total_Records,
    SUM(Sales) AS Total_Revenue,
    SUM(Profit) AS Total_Profit,
    COUNT(DISTINCT "Order ID") AS Total_Orders,
    COUNT(DISTINCT "Customer ID") AS Total_Customers,
    COUNT(DISTINCT "Product ID") AS Total_Products,
    SUM(Quantity) AS Total_Units,
    AVG(Discount) AS Average_Discount,
    SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)
        AS Loss_Making_Records,
    SUM(Shipping_Days) AS Total_Shipping_Days
FROM sales;

