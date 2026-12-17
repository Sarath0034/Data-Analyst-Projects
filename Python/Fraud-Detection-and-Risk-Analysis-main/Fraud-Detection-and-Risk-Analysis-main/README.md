# Fraud Detection & Risk Analysis Dashboard

badges:  ![SQL](https://img.shields.io/badge/SQL-PostgreSQL-blue)
![Python](https://img.shields.io/badge/Python-3.x-yellow)
![Power BI](https://img.shields.io/badge/PowerBI-Dashboard-orange)
![Excel](https://img.shields.io/badge/Excel-Analysis-green)


Executive Summary

A business intelligence and risk analytics solution designed to identify fraudulent transaction patterns, high-risk transaction behaviour and areas requiring stronger monitoring.

The project processes more than 6.3 million financial transactions and combines SQL analysis, Python-based data analysis and Power BI reporting to transform transaction-level data into actionable fraud-risk insights.

The objective is not simply to count fraudulent transactions, but to answer a business question:

Where is financial risk concentrated, what behaviour is associated with that risk, and where should the business focus its monitoring resources?

---
Dashboard Preview


                                                         Executive_Dashboard.png

   <img width="938" height="583" alt="Dashboard_page_1" src="https://github.com/user-attachments/assets/5bf965db-ab43-43f6-8c1e-67bccd7a413a" />

                                                          Fraud_Investigation.png
   <img width="932" height="525" alt="Dashboard_page_2" src="https://github.com/user-attachments/assets/d6d69601-1505-4eb2-a26f-4cd82ce23d0c" />

                                                          Customer_Risk_Analysis.png
   <img width="937" height="526" alt="Dashboard_page_3" src="https://github.com/user-attachments/assets/ab025ab6-4c81-4920-9668-8a7d6ad88bc2" />

                                                           Operational_Analysis.png
   <img width="937" height="526" alt="Dashboard_page_4" src="https://github.com/user-attachments/assets/d9929fd8-a877-4ffd-8bfa-ebb691b67baa" />


---
Business Problem

Financial transaction systems can contain millions of records, making it difficult for business and risk teams to identify abnormal activity manually.

The analysis was designed to answer:

Which transaction types show the highest fraud exposure?
When does fraudulent activity occur?
Which transactions contribute most to fraud losses?
Which customer segments require greater monitoring?
Where should fraud prevention resources be prioritised?
Dataset

Dataset: PaySim Financial Transaction Dataset

6.3M+ transactions
8,213 fraudulent transactions
Multiple transaction types
Customer balance information
Fraud indicators

The dataset is used for analytical and portfolio purposes and does not represent the financial performance of a real client.

Analytical Approach
1. Data Preparation

Cleaned and transformed transaction-level data using Excel, Power Query and Python.

Created analytical fields including:

Transaction hour
Balance difference
Transaction amount category
Large transaction indicator
Risk score
Risk segment
Hour bucket
2. SQL Analysis

PostgreSQL was used to investigate:

Fraud by transaction type
Fraud rate
Fraud amount
Transaction behaviour
Customer-level risk
Time-based patterns
High-value transactions
3. Python Analysis

Python and Pandas were used for:

Exploratory data analysis
Fraud distribution analysis
Transaction behaviour analysis
Risk segmentation
Visual exploration
4. Power BI Reporting

Power BI was used to convert the analysis into an interactive business reporting layer.

Key Findings
Transaction Risk

CASH_OUT and TRANSFER transactions represent the primary areas of fraudulent activity in the dataset.

Fraud Rate

Fraud represents approximately 0.13% of total transactions, demonstrating that fraud is relatively rare compared with overall transaction volume.

Financial Exposure

High-value fraudulent transactions contribute disproportionately to total fraud loss.

Customer Risk

Customer-level segmentation helps identify groups requiring additional monitoring rather than treating every transaction with the same level of scrutiny.

Business Recommendations

Based on the analysis:

Prioritise monitoring of CASH_OUT and TRANSFER transactions.
Apply additional verification controls to high-value transactions.
Develop risk-based monitoring rather than applying identical controls to every transaction.
Continuously monitor high-risk customer segments.
Implement automated alerts for combinations of transaction type, transaction value and abnormal account behaviour.
Business Value

This type of analytics solution can help a fraud or risk team:

Identify risk concentration
Prioritise investigation workload
Monitor fraud exposure
Improve management reporting
Support risk-based control decisions
Technology

SQL: PostgreSQL

Python: Pandas, NumPy, Matplotlib, Jupyter

BI: Power BI

Data Preparation: Excel, Power Query

Repository Structure
Fraud_Detection_Project/
│
├── README.md
│
├── data/
│   ├── README.md
│   └── sample_data/
│
├── sql/
│   └── SQL_Queries.sql
│
├── notebooks/
│   └── Fraud_Analysis.ipynb
│
├── dashboard/
│   └── README.md
│
├── screenshots/
│   ├── Executive_Dashboard.png
│   ├── Fraud_Investigation.png
│   ├── Customer_Risk_Analysis.png
│   └── Operational_Analysis.png
│
└── documentation/
    └── Fraud_Detection_Report.pdf

GitHub Code
SQL Analysis
Python Analysis
Project Documentation
Disclaimer

This is a portfolio analytics project using a public financial transaction dataset. The findings demonstrate analytical methodology and should not be interpreted as the measured performance of a real financial institution.

Author

Asim Chakraborty

Data Analyst | SQL | Power BI | Excel | Python
