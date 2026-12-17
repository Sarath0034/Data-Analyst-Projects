import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
sys.path.append(str(SRC_DIR))

from database import DATABASE_PATH, get_engine  # noqa: E402
from fraud_analysis import run_query  # noqa: E402


st.set_page_config(page_title="Fintech Fraud Analytics", layout="wide")
st.title("Fintech Fraud Analytics")

if not DATABASE_PATH.exists():
    st.warning("Database not found. Run `python src\\load_data.py --source demo` first.")
    st.stop()

kpis = run_query("overall_kpis").iloc[0]
amount_bands = run_query("fraud_by_amount_band")
hourly = run_query("fraud_by_hour")
high_risk = run_query("high_risk_segments")

metric_1, metric_2, metric_3, metric_4 = st.columns(4)
metric_1.metric("Transactions", f"{int(kpis['total_transactions']):,}")
metric_2.metric("Fraud Transactions", f"{int(kpis['fraud_transactions']):,}")
metric_3.metric("Fraud Rate", f"{kpis['fraud_rate_pct']:.4f}%")
metric_4.metric("Fraud Amount", f"${kpis['total_fraud_amount']:,.2f}")

left, right = st.columns(2)

with left:
    st.subheader("Fraud Rate by Amount Band")
    fig = px.bar(
        amount_bands,
        x="amount_band",
        y="fraud_rate_pct",
        color="fraud_amount",
        color_continuous_scale="Reds",
        labels={"amount_band": "Amount Band", "fraud_rate_pct": "Fraud Rate (%)"},
    )
    st.plotly_chart(fig, width="stretch")

with right:
    st.subheader("Fraud Rate by Hour")
    fig = px.line(
        hourly,
        x="transaction_hour",
        y="fraud_rate_pct",
        markers=True,
        labels={"transaction_hour": "Hour", "fraud_rate_pct": "Fraud Rate (%)"},
    )
    st.plotly_chart(fig, width="stretch")

st.subheader("High-Risk Segments")
st.dataframe(high_risk, width="stretch")

st.subheader("Transaction Amount Distribution")
engine = get_engine(DATABASE_PATH)
transactions = pd.read_sql_query(
    """
    SELECT
        amount,
        CASE WHEN class = 1 THEN 'Fraud' ELSE 'Normal' END AS transaction_type
    FROM transactions
    WHERE amount <= 1000
    """,
    engine,
)
fig = px.histogram(transactions, x="amount", color="transaction_type", nbins=60, barmode="overlay")
fig.update_traces(opacity=0.7)
st.plotly_chart(fig, width="stretch")
