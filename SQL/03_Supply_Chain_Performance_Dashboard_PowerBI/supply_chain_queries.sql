-- Supply Chain Performance Dashboard SQL Queries

SELECT AVG(Fill_Rate) AS avg_fill_rate,
       AVG(Lead_Time_Days) AS avg_lead_time,
       AVG(Defect_Rate) AS avg_defect_rate
FROM supply_chain_data;

SELECT Supplier,
       AVG(Fill_Rate) AS fill_rate,
       AVG(Lead_Time_Days) AS avg_lead_time,
       AVG(Defect_Rate) AS defect_rate,
       SUM(Delivered_Qty) AS total_delivered
FROM supply_chain_data
GROUP BY Supplier
ORDER BY fill_rate DESC;

SELECT Item, SUM(Order_Qty) AS ordered, SUM(Delivered_Qty) AS delivered,
       AVG(Current_Stock) AS avg_stock
FROM supply_chain_data
GROUP BY Item
ORDER BY ordered DESC;