-- query: fraud_by_amount_band
SELECT
    amount_band,
    COUNT(*) AS transactions,
    SUM(CASE WHEN class = 1 THEN 1 ELSE 0 END) AS fraud_transactions,
    ROUND(100.0 * SUM(CASE WHEN class = 1 THEN 1 ELSE 0 END) / COUNT(*), 4) AS fraud_rate_pct,
    ROUND(SUM(amount), 2) AS total_amount,
    ROUND(SUM(CASE WHEN class = 1 THEN amount ELSE 0 END), 2) AS fraud_amount,
    ROUND(AVG(amount), 2) AS avg_amount
FROM transactions
GROUP BY amount_band
ORDER BY
    CASE amount_band
        WHEN '$0-$10' THEN 1
        WHEN '$10-$50' THEN 2
        WHEN '$50-$100' THEN 3
        WHEN '$100-$250' THEN 4
        WHEN '$250-$500' THEN 5
        WHEN '$500+' THEN 6
        ELSE 99
    END;

-- query: high_risk_segments
SELECT
    amount_band,
    transaction_hour,
    COUNT(*) AS transactions,
    SUM(CASE WHEN class = 1 THEN 1 ELSE 0 END) AS fraud_transactions,
    ROUND(100.0 * SUM(CASE WHEN class = 1 THEN 1 ELSE 0 END) / COUNT(*), 4) AS fraud_rate_pct,
    ROUND(SUM(CASE WHEN class = 1 THEN amount ELSE 0 END), 2) AS fraud_amount
FROM transactions
GROUP BY amount_band, transaction_hour
HAVING COUNT(*) >= 5
ORDER BY fraud_rate_pct DESC, fraud_transactions DESC, fraud_amount DESC
LIMIT 20;

-- query: feature_risk_profile
SELECT
    ROUND(AVG(CASE WHEN class = 1 THEN v1 END), 4) AS fraud_avg_v1,
    ROUND(AVG(CASE WHEN class = 0 THEN v1 END), 4) AS normal_avg_v1,
    ROUND(AVG(CASE WHEN class = 1 THEN v2 END), 4) AS fraud_avg_v2,
    ROUND(AVG(CASE WHEN class = 0 THEN v2 END), 4) AS normal_avg_v2,
    ROUND(AVG(CASE WHEN class = 1 THEN v3 END), 4) AS fraud_avg_v3,
    ROUND(AVG(CASE WHEN class = 0 THEN v3 END), 4) AS normal_avg_v3,
    ROUND(AVG(CASE WHEN class = 1 THEN v4 END), 4) AS fraud_avg_v4,
    ROUND(AVG(CASE WHEN class = 0 THEN v4 END), 4) AS normal_avg_v4,
    ROUND(AVG(CASE WHEN class = 1 THEN v14 END), 4) AS fraud_avg_v14,
    ROUND(AVG(CASE WHEN class = 0 THEN v14 END), 4) AS normal_avg_v14,
    ROUND(AVG(CASE WHEN class = 1 THEN amount END), 2) AS fraud_avg_amount,
    ROUND(AVG(CASE WHEN class = 0 THEN amount END), 2) AS normal_avg_amount
FROM transactions;
