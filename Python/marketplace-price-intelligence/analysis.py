"""Portfolio #4 — Marketplace Price Intelligence"""
import pandas as pd
import numpy as np

df = pd.read_csv("Portfolio_04_Marketplace_Price_Intelligence.csv")

# Marketplace profitability
marketplace = df.groupby("Marketplace").agg(
    Revenue=("Revenue","sum"),
    GrossProfit=("GrossProfit","sum"),
    AvgMargin=("MarginPct","mean"),
    UnitsSold=("UnitsSold","sum")
).sort_values("GrossProfit", ascending=False)
print(marketplace)

# Best opportunities
top = df.sort_values(["OpportunityScore","GrossProfit"], ascending=False).head(20)
print(top[["ProductID","ProductName","Marketplace","SellingPrice",
           "UnitProfit","MarginPct","UnitsSold","OpportunityScore","Recommendation"]])

# Price-position analysis
print(df.groupby("Marketplace")["PriceVsMedianPct"].mean().sort_values())

# Category analysis
print(df.groupby("Category").agg(
    Revenue=("Revenue","sum"),
    Profit=("GrossProfit","sum"),
    Margin=("MarginPct","mean"),
    Score=("OpportunityScore","mean")
).sort_values("Profit",ascending=False))

# Recommended scale candidates
scale = df[df["Recommendation"]=="Scale"].sort_values("OpportunityScore",ascending=False)
scale.to_csv("scale_candidates.csv",index=False)
