# Portfolio #4 — Marketplace Price Intelligence

## Objective
Build a competitive-pricing and profitability analysis across multiple marketplaces to identify products worth scaling, optimizing, or reviewing.

## Dataset
- **300 products**
- **4 marketplaces**
- **1,200 product-marketplace observations**
- Categories: Electronics, Beauty, Home & Living, Fashion, Sports, Accessories

## Tools
Python, Pandas, NumPy, Matplotlib

## Metrics
- Selling Price
- Supplier Cost
- Platform Fee
- Unit Profit
- Gross Profit
- Margin %
- Competitor Median Price
- Price vs Market Median %
- Units Sold
- Rating
- Opportunity Score

## Opportunity Model
The score combines:
- **35% unit-profit strength**
- **35% sales demand**
- **15% customer rating**
- **15% price competitiveness**

Products are classified as **Scale, Grow, Optimize, or Review**.

## Key Findings
1. **Marketplace D** generated the highest total gross profit in the simulated marketplace dataset.
2. **Accessories** was the strongest category by gross profit.
3. **9 product-marketplace opportunities** qualified for the `Scale` recommendation.
4. Price alone is not used to select products; platform fees, demand, margin, and rating are incorporated.
5. Products priced near the competitive median can still outperform cheaper competitors when demand and margin are stronger.

## Business Value
This project demonstrates how an analyst can turn competitor-pricing data into commercial decisions rather than simply reporting the cheapest listing.

## Interview Pitch
> I built a marketplace price-intelligence model covering 300 products across four marketplaces. I calculated platform-adjusted profitability, benchmarked each listing against the median competitor price, and built an opportunity score using profit, demand, rating, and price competitiveness. The final output classifies opportunities into Scale, Grow, Optimize, or Review.

## Files
- `Portfolio_04_Marketplace_Price_Intelligence.csv`
- `Portfolio_04_Price_Intelligence_Analysis.py`
- `Portfolio_04_Profit_by_Marketplace.png`
- `Portfolio_04_Profit_by_Category.png`
- `README_Portfolio_04.md`

## Portfolio Progress
1. Excel E-Commerce Dashboard — Complete
2. SQL Business Analysis — Complete
3. Python Customer Churn — Complete
4. Marketplace Price Intelligence — **Complete**
5. Executive BI Dashboard — Next
