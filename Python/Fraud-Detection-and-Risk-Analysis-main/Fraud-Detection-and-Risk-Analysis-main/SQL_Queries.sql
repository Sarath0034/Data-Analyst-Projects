--Create Table

CREATE TABLE transactions(
step INT,
type VARCHAR(50),
amount NUMERIC,
nameOrig VARCHAR(100),
oldbalanceOrg NUMERIC,
newbalanceOrig NUMERIC,
nameDest VARCHAR(100),
oldbalanceDest NUMERIC,
newbalanceDest NUMERIC,
isFraud INT,
isFlaggedFraud INT
);


--KPI Query


SELECT
COUNT(*) total_transactions,
SUM(amount) total_amount,
SUM(isFraud) fraud_transactions
FROM transactions;

--Fraud Rate

SELECT
ROUND(
SUM(isFraud)*100.0/COUNT(*),
2
) fraud_rate
FROM transactions;

--Fraud Loss

SELECT
SUM(amount)
FROM transactions
WHERE isFraud=1;

--Fraud by Transaction Type

SELECT
type,
COUNT(*) transactions,
SUM(isFraud) fraud_count
FROM transactions
GROUP BY type
ORDER BY fraud_count DESC;

--Top Risk Customers

SELECT
nameOrig,
COUNT(*) fraud_attempts,
SUM(amount) loss_amount
FROM transactions
WHERE isFraud=1
GROUP BY nameOrig
ORDER BY loss_amount DESC
LIMIT 20;


--Advanced SQL
--Window Functions

SELECT
nameOrig,
amount,
ROW_NUMBER()
OVER(PARTITION BY nameOrig
ORDER BY amount DESC)
FROM transactions;

--Running Fraud Amount

SELECT
step,
SUM(amount)
OVER(ORDER BY step)
AS running_fraud_amount
FROM transactions
WHERE isFraud=1;


--Fraud Percentage by Type

SELECT
type,
ROUND(
SUM(isFraud)*100.0/COUNT(*),
2
) fraud_percent
FROM transactions
GROUP BY type;














