-- query: overall_kpis
SELECT
    COUNT(*) AS total_transactions,
    SUM(CASE WHEN class = 1 THEN 1 ELSE 0 END) AS fraud_transactions,
    ROUND(100.0 * SUM(CASE WHEN class = 1 THEN 1 ELSE 0 END) / COUNT(*), 4) AS fraud_rate_pct,
    ROUND(SUM(amount), 2) AS total_transaction_amount,
    ROUND(SUM(CASE WHEN class = 1 THEN amount ELSE 0 END), 2) AS total_fraud_amount,
    ROUND(AVG(amount), 2) AS avg_transaction_amount,
    ROUND(AVG(CASE WHEN class = 1 THEN amount END), 2) AS avg_fraud_amount,
    ROUND(AVG(CASE WHEN class = 0 THEN amount END), 2) AS avg_normal_amount
FROM transactions;

-- query: class_summary
SELECT
    CASE WHEN class = 1 THEN 'Fraud' ELSE 'Normal' END AS transaction_type,
    COUNT(*) AS transactions,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM transactions), 4) AS share_pct,
    ROUND(SUM(amount), 2) AS amount_total,
    ROUND(AVG(amount), 2) AS amount_avg,
    ROUND(MIN(amount), 2) AS amount_min,
    ROUND(MAX(amount), 2) AS amount_max
FROM transactions
GROUP BY class
ORDER BY class;

-- query: fraud_by_hour
SELECT
    transaction_hour,
    COUNT(*) AS transactions,
    SUM(CASE WHEN class = 1 THEN 1 ELSE 0 END) AS fraud_transactions,
    ROUND(100.0 * SUM(CASE WHEN class = 1 THEN 1 ELSE 0 END) / COUNT(*), 4) AS fraud_rate_pct,
    ROUND(SUM(CASE WHEN class = 1 THEN amount ELSE 0 END), 2) AS fraud_amount
FROM transactions
GROUP BY transaction_hour
ORDER BY transaction_hour;
