-- ============================================================
-- PLP CAPSTONE 6A
-- Retail Sales Performance and Inventory Management Analysis
-- Database: data/processed/retail_analysis.db
-- ============================================================


-- QUESTION 1:
-- Which stores generate net sales above the average store?
-- HAVING filters the grouped store-level results.

WITH store_sales AS (
    SELECT
        Store,
        SUM("Sales Amount") AS Net_Sales,
        SUM("Number of Transactions") AS Recorded_Transactions
    FROM sales_clean
    GROUP BY Store
    HAVING SUM("Sales Amount") > (
        SELECT AVG(Store_Net_Sales)
        FROM (
            SELECT SUM("Sales Amount") AS Store_Net_Sales
            FROM sales_clean
            GROUP BY Store
        )
    )
)
SELECT
    Store,
    ROUND(Net_Sales, 2) AS Net_Sales,
    Recorded_Transactions
FROM store_sales
ORDER BY Net_Sales DESC;

-- QUESTION 2:
-- Which product categories generate the highest net sales?

SELECT
    "Product Category" AS Product_Category,
    ROUND(SUM("Sales Amount"), 2) AS Net_Sales,
    SUM("Qty Sold") AS Net_Quantity,
    SUM("Number of Transactions") AS Recorded_Transactions
FROM sales_clean
GROUP BY "Product Category"
ORDER BY Net_Sales DESC;


-- QUESTION 3:
-- How does sales performance change monthly?
-- LAG compares each month with the preceding month.

WITH monthly_sales AS (
    SELECT
        strftime('%Y-%m', "Transaction Date") AS Sales_Month,
        SUM("Sales Amount") AS Net_Sales,
        SUM("Number of Transactions") AS Recorded_Transactions
    FROM sales_clean
    GROUP BY strftime('%Y-%m', "Transaction Date")
),
monthly_comparison AS (
    SELECT
        Sales_Month,
        Net_Sales,
        Recorded_Transactions,
        LAG(Net_Sales) OVER (
            ORDER BY Sales_Month
        ) AS Previous_Month_Sales
    FROM monthly_sales
)
SELECT
    Sales_Month,
    ROUND(Net_Sales, 2) AS Net_Sales,
    Recorded_Transactions,
    ROUND(Previous_Month_Sales, 2) AS Previous_Month_Sales,
    ROUND(
        Net_Sales - Previous_Month_Sales, 2
    ) AS Change_in_Sales,
    ROUND(
        100.0 * (Net_Sales - Previous_Month_Sales)
        / NULLIF(Previous_Month_Sales, 0), 2
    ) AS Month_on_Month_Change_Pct
FROM monthly_comparison
ORDER BY Sales_Month;


-- QUESTION 4:
-- What is the scale and financial impact of returns?

SELECT
    CASE
        WHEN "Is Return" = 1 THEN 'Return'
        ELSE 'Non-return'
    END AS Record_Type,
    COUNT(*) AS Sales_Records,
    SUM("Number of Transactions") AS Recorded_Transactions,
    SUM("Qty Sold") AS Net_Quantity,
    ROUND(SUM("Sales Amount"), 2) AS Net_Sales,
    ROUND(SUM("Cogs"), 2) AS Net_COGS,
    SUM(
        CASE
            WHEN "Reason of Return" IS NULL THEN 1
            ELSE 0
        END
    ) AS Missing_Return_Reasons
FROM sales_clean
GROUP BY "Is Return"
ORDER BY "Is Return";


-- QUESTION 5:
-- How does recorded inventory vary across stores
-- at the reporting cutoff of 2026-04-24?
-- Only inventory records active on the reporting date are included.
-- Positive, zero and negative quantities are shown separately.
-- This is a recorded inventory position, not proof of
-- physical stock availability.

SELECT
    Store,
    COUNT(*) AS Inventory_Records,
    SUM(
        CASE WHEN "Qty on hand" > 0
        THEN "Qty on hand" ELSE 0 END
    ) AS Positive_Stock_Quantity,
    SUM(
        CASE WHEN "Qty on hand" = 0
        THEN 1 ELSE 0 END
    ) AS Zero_Quantity_Records,
    SUM(
        CASE WHEN "Qty on hand" < 0
        THEN 1 ELSE 0 END
    ) AS Negative_Quantity_Records,
    ROUND(
        SUM(
            CASE WHEN "Qty on hand" > 0
            THEN "Cost of Stocks" ELSE 0 END
        ), 2
    ) AS Recorded_Cost_of_Positive_Stock
FROM inventory_clean
WHERE "Start Date" <= '2026-04-24'
  AND "End Date" >= '2026-04-24'
GROUP BY Store
ORDER BY Positive_Stock_Quantity DESC;

-- QUESTION 6:
-- How do category sales compare with inventory at the
-- reporting cutoff of 2026-04-24?
--
-- Sales are aggregated separately from inventory before
-- joining. This prevents the many-to-many join from
-- multiplying sales or inventory totals.
--
-- Inventory is a one-day reporting-cutoff position.
-- It is not a stock-turnover or stock-availability measure.

WITH category_sales AS (
    SELECT
        "Product Category" AS Product_Category,
        SUM("Sales Amount") AS Net_Sales,
        SUM("Qty Sold") AS Net_Quantity,
        SUM("Number of Transactions") AS Recorded_Transactions
    FROM sales_clean
    GROUP BY "Product Category"
),
category_inventory AS (
    SELECT
        "Product Category" AS Product_Category,
        SUM(
            CASE WHEN "Qty on hand" > 0
            THEN "Qty on hand" ELSE 0 END
        ) AS Positive_Stock_Quantity,
        SUM(
            CASE WHEN "Qty on hand" > 0
            THEN "Cost of Stocks" ELSE 0 END
        ) AS Positive_Stock_Cost,
        SUM(
            CASE WHEN "Qty on hand" = 0
            THEN 1 ELSE 0 END
        ) AS Zero_Quantity_Records,
        SUM(
            CASE WHEN "Qty on hand" < 0
            THEN 1 ELSE 0 END
        ) AS Negative_Quantity_Records
    FROM inventory_clean
    WHERE "Start Date" <= '2026-04-24'
      AND "End Date" >= '2026-04-24'
    GROUP BY "Product Category"
)
SELECT
    s.Product_Category,
    ROUND(s.Net_Sales, 2) AS Net_Sales,
    s.Net_Quantity,
    s.Recorded_Transactions,
    COALESCE(i.Positive_Stock_Quantity, 0)
        AS Positive_Stock_Quantity,
    ROUND(COALESCE(i.Positive_Stock_Cost, 0), 2)
        AS Positive_Stock_Cost,
    COALESCE(i.Zero_Quantity_Records, 0)
        AS Zero_Quantity_Records,
    COALESCE(i.Negative_Quantity_Records, 0)
        AS Negative_Quantity_Records
FROM category_sales s
LEFT JOIN category_inventory i
    ON s.Product_Category = i.Product_Category
ORDER BY s.Net_Sales DESC;


