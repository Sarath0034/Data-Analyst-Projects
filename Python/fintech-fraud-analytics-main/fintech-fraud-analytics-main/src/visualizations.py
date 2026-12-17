from pathlib import Path
import os

os.environ.setdefault("MPLCONFIGDIR", str(Path(__file__).resolve().parents[1] / ".matplotlib-cache"))

import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px

from database import DATABASE_PATH, FIGURES_DIR, get_engine
from fraud_analysis import run_query


def save_class_distribution(output_dir: Path = FIGURES_DIR) -> Path:
    """Create a Matplotlib bar chart comparing normal and fraudulent transactions."""
    output_dir.mkdir(parents=True, exist_ok=True)
    class_summary = run_query("class_summary")

    plt.figure(figsize=(7, 5))
    plt.bar(class_summary["transaction_type"], class_summary["transactions"], color=["#2E86AB", "#D64550"])
    plt.title("Normal vs Fraudulent Transactions")
    plt.xlabel("Transaction Type")
    plt.ylabel("Number of Transactions")
    plt.tight_layout()

    output_path = output_dir / "class_distribution.png"
    plt.savefig(output_path, dpi=150)
    plt.close()
    return output_path


def save_amount_band_chart(output_dir: Path = FIGURES_DIR) -> Path:
    """Create an interactive Plotly chart showing fraud rate by amount band."""
    output_dir.mkdir(parents=True, exist_ok=True)
    band_summary = run_query("fraud_by_amount_band")

    fig = px.bar(
        band_summary,
        x="amount_band",
        y="fraud_rate_pct",
        text="fraud_rate_pct",
        color="fraud_amount",
        color_continuous_scale="Reds",
        title="Fraud Rate by Transaction Amount Band",
        labels={
            "amount_band": "Amount Band",
            "fraud_rate_pct": "Fraud Rate (%)",
            "fraud_amount": "Fraud Amount",
        },
    )
    fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
    fig.update_layout(yaxis_ticksuffix="%", uniformtext_minsize=8, uniformtext_mode="hide")

    output_path = output_dir / "fraud_by_amount_band.html"
    fig.write_html(output_path)
    return output_path


def save_hourly_fraud_chart(output_dir: Path = FIGURES_DIR) -> Path:
    """Create an interactive line chart showing fraud rate by hour."""
    output_dir.mkdir(parents=True, exist_ok=True)
    hourly_summary = run_query("fraud_by_hour")

    fig = px.line(
        hourly_summary,
        x="transaction_hour",
        y="fraud_rate_pct",
        markers=True,
        title="Fraud Rate by Transaction Hour",
        labels={"transaction_hour": "Hour of Day", "fraud_rate_pct": "Fraud Rate (%)"},
    )
    fig.update_layout(xaxis=dict(dtick=1), yaxis_ticksuffix="%")

    output_path = output_dir / "fraud_by_hour.html"
    fig.write_html(output_path)
    return output_path


def save_amount_distribution(output_dir: Path = FIGURES_DIR) -> Path:
    """Create an interactive histogram comparing normal and fraudulent transaction amounts."""
    output_dir.mkdir(parents=True, exist_ok=True)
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

    fig = px.histogram(
        transactions,
        x="amount",
        color="transaction_type",
        nbins=60,
        barmode="overlay",
        title="Transaction Amount Distribution",
        labels={"amount": "Transaction Amount", "transaction_type": "Type"},
    )
    fig.update_traces(opacity=0.7)

    output_path = output_dir / "amount_distribution.html"
    fig.write_html(output_path)
    return output_path


def create_all_charts(output_dir: Path = FIGURES_DIR) -> list[Path]:
    """Generate all project charts."""
    chart_paths = [
        save_class_distribution(output_dir),
        save_amount_band_chart(output_dir),
        save_hourly_fraud_chart(output_dir),
        save_amount_distribution(output_dir),
    ]
    for chart_path in chart_paths:
        print(f"Saved chart: {chart_path}")
    return chart_paths


if __name__ == "__main__":
    create_all_charts()
