from pathlib import Path

import pandas as pd

from database import DATABASE_PATH, TABLES_DIR, get_engine, load_named_queries


def run_query(query_name: str) -> pd.DataFrame:
    """Run one named SQL query and return the result as a DataFrame."""
    queries = load_named_queries("fraud_kpis.sql", "fraud_segments.sql")
    if query_name not in queries:
        raise KeyError(f"Unknown query name: {query_name}")

    engine = get_engine(DATABASE_PATH)
    return pd.read_sql_query(queries[query_name], engine)


def run_all_analytics(output_dir: Path = TABLES_DIR) -> dict[str, pd.DataFrame]:
    """Run all fraud analytics queries and save each result as a CSV."""
    output_dir.mkdir(parents=True, exist_ok=True)
    queries = load_named_queries("fraud_kpis.sql", "fraud_segments.sql")
    engine = get_engine(DATABASE_PATH)
    results: dict[str, pd.DataFrame] = {}

    for query_name, sql in queries.items():
        result = pd.read_sql_query(sql, engine)
        result.to_csv(output_dir / f"{query_name}.csv", index=False)
        results[query_name] = result
        print(f"Saved {query_name} to {output_dir / f'{query_name}.csv'}")

    return results


def print_key_findings(results: dict[str, pd.DataFrame]) -> None:
    """Print the most important results in plain English."""
    kpis = results["overall_kpis"].iloc[0]
    riskiest_band = results["fraud_by_amount_band"].sort_values("fraud_rate_pct", ascending=False).iloc[0]

    print("\nKey findings")
    print(f"- Overall fraud rate: {kpis['fraud_rate_pct']}%")
    print(f"- Total fraud amount: ${kpis['total_fraud_amount']:,.2f}")
    print(f"- Highest-risk amount band: {riskiest_band['amount_band']} ({riskiest_band['fraud_rate_pct']}%)")


def main() -> None:
    results = run_all_analytics()
    print_key_findings(results)


if __name__ == "__main__":
    main()
