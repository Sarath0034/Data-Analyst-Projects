from datetime import datetime
from pathlib import Path

from database import REPORTS_DIR, TABLES_DIR
from fraud_analysis import run_all_analytics
from visualizations import create_all_charts


def dataframe_to_html_table(df, max_rows: int = 10) -> str:
    """Convert a DataFrame into a compact HTML table for the report."""
    return df.head(max_rows).to_html(index=False, classes="data-table", border=0)


def generate_report(output_path: Path = REPORTS_DIR / "fraud_report.html") -> Path:
    """Generate a standalone HTML report with KPIs, tables, and chart links."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    TABLES_DIR.mkdir(parents=True, exist_ok=True)

    results = run_all_analytics(TABLES_DIR)
    chart_paths = create_all_charts()

    kpis = results["overall_kpis"].iloc[0]
    riskiest_segments = results["high_risk_segments"]
    amount_bands = results["fraud_by_amount_band"]
    class_summary = results["class_summary"]
    feature_profile = results["feature_risk_profile"]

    chart_links = "\n".join(
        f'<li><a href="figures/{chart.name}">{chart.name}</a></li>' for chart in chart_paths if chart.suffix == ".html"
    )

    html = f"""
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Fintech Fraud Analytics Report</title>
  <style>
    body {{
      font-family: Arial, sans-serif;
      margin: 32px;
      color: #202124;
      line-height: 1.45;
    }}
    h1, h2 {{
      color: #12355B;
    }}
    .kpi-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 16px;
      margin: 24px 0;
    }}
    .kpi {{
      border: 1px solid #DADCE0;
      border-radius: 8px;
      padding: 16px;
      background: #F8FAFC;
    }}
    .kpi strong {{
      display: block;
      font-size: 22px;
      color: #D64550;
      margin-top: 8px;
    }}
    .data-table {{
      border-collapse: collapse;
      width: 100%;
      margin-bottom: 24px;
      font-size: 14px;
    }}
    .data-table th, .data-table td {{
      border: 1px solid #DADCE0;
      padding: 8px;
      text-align: left;
    }}
    .data-table th {{
      background: #EAF2F8;
    }}
  </style>
</head>
<body>
  <h1>Fintech Fraud Analytics Report</h1>
  <p>Generated on {datetime.now().strftime("%Y-%m-%d %H:%M")}.</p>

  <h2>Executive Summary</h2>
  <div class="kpi-grid">
    <div class="kpi">Total transactions<strong>{int(kpis["total_transactions"]):,}</strong></div>
    <div class="kpi">Fraud transactions<strong>{int(kpis["fraud_transactions"]):,}</strong></div>
    <div class="kpi">Fraud rate<strong>{kpis["fraud_rate_pct"]:.4f}%</strong></div>
    <div class="kpi">Total fraud amount<strong>${kpis["total_fraud_amount"]:,.2f}</strong></div>
  </div>

  <p>
    Fraud is a low-frequency, high-impact risk. The strongest monitoring view is not only the total
    number of fraud cases, but also the fraud rate by amount band, the fraud amount at risk, and the
    specific time-and-amount segments where fraud is concentrated.
  </p>

  <h2>Class Summary</h2>
  {dataframe_to_html_table(class_summary)}

  <h2>Fraud by Amount Band</h2>
  {dataframe_to_html_table(amount_bands)}

  <h2>Highest-Risk Segments</h2>
  {dataframe_to_html_table(riskiest_segments)}

  <h2>Normal vs Fraud Feature Profile</h2>
  {dataframe_to_html_table(feature_profile)}

  <h2>Chart Files</h2>
  <ul>
    {chart_links}
    <li><a href="figures/class_distribution.png">class_distribution.png</a></li>
  </ul>

  <h2>Recommended Fraud Monitoring KPIs</h2>
  <ul>
    <li>Fraud rate by transaction count</li>
    <li>Total fraud amount and average fraud amount</li>
    <li>Fraud rate by amount band</li>
    <li>Fraud concentration by time of day</li>
    <li>High-risk segment list for analyst review</li>
    <li>False-positive review rate if model alerts are added later</li>
  </ul>
</body>
</html>
"""
    output_path.write_text(html, encoding="utf-8")
    print(f"Generated report: {output_path}")
    return output_path


if __name__ == "__main__":
    generate_report()
