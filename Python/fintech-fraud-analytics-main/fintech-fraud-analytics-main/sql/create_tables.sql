DROP TABLE IF EXISTS transactions;

CREATE TABLE transactions (
    transaction_id INTEGER PRIMARY KEY,
    time_seconds REAL,
    amount REAL NOT NULL,
    class INTEGER NOT NULL,
    transaction_hour INTEGER,
    amount_band TEXT,
    v1 REAL,
    v2 REAL,
    v3 REAL,
    v4 REAL,
    v5 REAL,
    v6 REAL,
    v7 REAL,
    v8 REAL,
    v9 REAL,
    v10 REAL,
    v11 REAL,
    v12 REAL,
    v13 REAL,
    v14 REAL,
    v15 REAL,
    v16 REAL,
    v17 REAL,
    v18 REAL,
    v19 REAL,
    v20 REAL,
    v21 REAL,
    v22 REAL,
    v23 REAL,
    v24 REAL,
    v25 REAL,
    v26 REAL,
    v27 REAL,
    v28 REAL
);

CREATE INDEX idx_transactions_class ON transactions (class);
CREATE INDEX idx_transactions_amount ON transactions (amount);
CREATE INDEX idx_transactions_hour ON transactions (transaction_hour);
CREATE INDEX idx_transactions_amount_band ON transactions (amount_band);
