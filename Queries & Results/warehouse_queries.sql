-- Create a Database Warehouse
USE warehouse;

-- Create the Table for loading CSV
CREATE TABLE operational_data (
    YEAR INT,
    MONTH INT,
    SUPPLIER VARCHAR(100),
    ITEM_CODE VARCHAR(50),
    ITEM_DESCRIPTION VARCHAR(255),
    ITEM_TYPE VARCHAR(50),
    RETAIL_SALES DECIMAL(10, 2), 
    RETAIL_TRANSFERS INT,
    WAREHOUSE_SALES DECIMAL(10, 2), 
    Associate_ID VARCHAR(20),
    Bin_Location_ID VARCHAR(20),
    Quality_Defect_Code INT -- 0 for no defect, 1/2/3 for defect types
);

-- Loaded the Data from csv using import wizard

-- Goal: Identify the top 5 associates with the highest number of defects 
--       (Quality Defect Code > 0) for targeted training and feedback.
SELECT 
    Associate_ID,
    COUNT(*) AS Total_Transactions,
    SUM(CASE WHEN Quality_Defect_Code > 0 THEN 1 ELSE 0 END) AS Total_Defects,
    CAST(SUM(CASE WHEN Quality_Defect_Code > 0 THEN 1 ELSE 0 END) AS REAL) * 100.0 / COUNT(*) AS Defect_Rate_Percent
FROM 
    operational_data
GROUP BY 
    Associate_ID
ORDER BY 
    Total_Defects DESC
LIMIT 5;

-- Goal: Find the top 5 Bin Locations that are contributing the most to quality issues (Code 2: Wrong Bin).
-- This identifies if a specific physical area needs auditing or better signage.
SELECT 
    Bin_Location_ID,
    SUM(CASE WHEN Quality_Defect_Code = 2 THEN 1 ELSE 0 END) AS Total_Wrong_Bin_Errors,
    COUNT(CASE WHEN Quality_Defect_Code > 0 THEN 1 END) AS Total_Defects_In_Bin,
    COUNT(*) AS Total_Transactions_In_Bin
FROM 
    operational_data
GROUP BY 
    Bin_Location_ID
HAVING 
    Total_Wrong_Bin_Errors > 0
ORDER BY 
    Total_Wrong_Bin_Errors DESC
LIMIT 5;

-- Goal: Aggregate all quality defects by week for the Weekly Business Review (WBR) line chart.
SELECT 
    CONCAT(YEAR, '-', LPAD(WEEK(STR_TO_DATE(CONCAT(YEAR, '-', MONTH, '-01'), '%Y-%m-%d'), 1), 2, '0')) AS Year_Week,
    COUNT(*) AS Total_Transactions,
    SUM(CASE WHEN Quality_Defect_Code > 0 THEN 1 ELSE 0 END) AS Total_Defects
FROM 
    operational_data
GROUP BY 
    Year_Week
ORDER BY 
    Year_Week;





