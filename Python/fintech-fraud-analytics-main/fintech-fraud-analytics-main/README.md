# Fintech Fraud Analytics

Beginner-friendly Python + SQL portfolio project for credit card fraud analytics. The project loads transaction data into SQLite, answers fraud business questions with SQL, creates Python charts, generates an HTML report, and includes an optional Streamlit dashboard.

This project is designed for the Kaggle Credit Card Fraud Detection dataset (`mlg-ulb/creditcardfraud`), which contains anonymized credit card transactions with `Time`, `Amount`, PCA features `V1` to `V28`, and `Class` where `1` means fraud and `0` means normal.

## Tech Stack

- Python
- Pandas
- SQLite
- SQLAlchemy
- Matplotlib
- Plotly
- Jupyter Notebook
- Streamlit

## Project Structure

```text
fintech-fraud-analytics/
  data/
    raw/
    processed/
  notebooks/
    01_data_exploration.ipynb
  src/
    database.py
    load_data.py
    fraud_analysis.py
    visualizations.py
    report_generator.py
  sql/
    create_tables.sql
    fraud_kpis.sql
    fraud_segments.sql
  reports/
  app/
    streamlit_app.py
  README.md
  requirements.txt
  .gitignore
```

## Quick Start on Windows

```powershell
cd C:\Users\Sarath\OneDrive\Desktop\kaggle-sql-powerbi-project\fintech-fraud-analytics
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Load the included demo dataset:

```powershell
python src\load_data.py --source demo
```

Or use the real Kaggle CSV:

```powershell
# Download creditcard.csv from Kaggle and place it here:
# data\raw\creditcard.csv
python src\load_data.py --source csv
```

Run the SQL analytics:

```powershell
python src\fraud_analysis.py
```

Create charts:

```powershell
python src\visualizations.py
```

Generate the HTML report:

```powershell
python src\report_generator.py
```

Launch the optional Streamlit dashboard:

```powershell
streamlit run app\streamlit_app.py
```

Open the notebook:

```powershell
jupyter notebook notebooks\01_data_exploration.ipynb
```

## Business Questions Answered

- What is the overall fraud rate?
- What is the total fraud amount?
- How does fraud vary by transaction amount?
- What are the highest-risk transaction ranges?
- What transaction patterns are most associated with fraud?
- How do normal and fraudulent transactions differ?
- What fraud monitoring KPIs should a fintech company track?

## SQL Analysis Included

The SQL files in `sql/` answer the project questions:

- `fraud_kpis.sql`: overall KPIs, class summary, fraud by hour
- `fraud_segments.sql`: fraud by amount band, high-risk segments, feature profile
- `create_tables.sql`: SQLite table schema and indexes

## Key Outputs

After running the scripts, the project creates:

- `data\processed\fraud_analytics.sqlite`
- `reports\tables\*.csv`
- `reports\figures\*.png`
- `reports\figures\*.html`
- `reports\fraud_report.html`

## Fraud Monitoring KPIs

A fintech company should track:

- Fraud rate by transaction count
- Total fraud amount
- Average fraud amount
- Fraud rate by transaction amount band
- Fraud concentration by time of day
- Highest-risk segment list
- Manual review volume
- Alert precision and false-positive rate if model alerts are added later

## Resume Bullets

- Built an end-to-end fintech fraud analytics project using Python, Pandas, SQLite, SQLAlchemy, Matplotlib, and Plotly.
- Designed a SQLite transaction database and wrote SQL queries to measure fraud rate, fraud amount, high-risk amount bands, hourly fraud trends, and fraud behavior patterns.
- Automated data loading, SQL execution, chart generation, and HTML reporting for a GitHub-ready analytics portfolio project.
- Created an optional Streamlit dashboard to monitor fraud KPIs and high-risk transaction segments.

## Interview Explanation

This project simulates how a fintech analytics team could monitor credit card fraud. I loaded transaction-level data into SQLite, wrote SQL queries to calculate fraud KPIs and risk segments, used Python to automate the workflow, and created charts and an HTML report for business stakeholders. The main business value is turning raw transaction data into repeatable fraud monitoring metrics such as fraud rate, total fraud exposure, risky amount ranges, and time-based fraud concentration.

## Notes

The Kaggle dataset is highly imbalanced, which is realistic for fraud analytics. This project focuses on analytics and reporting rather than machine learning. A strong next step would be to add a fraud scoring model and evaluate it with precision, recall, F1 score, and precision-recall AUC.
