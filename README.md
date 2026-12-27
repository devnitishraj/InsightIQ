
# InsightIQ – Business Intelligence & Sales Analytics Platform

## Project Overview

InsightIQ is a business intelligence and sales analytics project developed as part of the ReadyNest Corp Data Analytics Internship – Winter 2026–27.

The project transforms raw retail sales data into actionable business insights through data cleaning, exploratory data analysis, SQL analytics, KPI calculation, and interactive Power BI dashboards.

## Developer

- **Name:** Nitish Raj
- **University:** CGC University, Mohali
- **Program:** BCA (Artificial Intelligence & Machine Learning)
- **Role:** Data Analytics Intern
- **Organization:** ReadyNest Corp

## Business Objectives

- Analyze monthly sales and profitability trends.
- Identify high-performing product categories.
- Evaluate regional sales performance.
- Understand customer segment performance.
- Investigate the relationship between discounts and profitability.
- Support data-driven business decisions.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQLite | Database management |
| SQL | Business analytics |
| OpenPyXL | Excel documentation |
| Jupyter Notebook | Analytical development |
| Power BI | Interactive dashboards |
| Git & GitHub | Version control |

## Dataset

- **Dataset:** Sample Superstore
- **Source:** Kaggle
- **Original Records:** 9,994
- **Original Columns:** 21
- **Processed Columns:** 31
- **Date Range:** January 2014 – December 2017

[Download Dataset from Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)

## Key Performance Indicators

| KPI | Value |
|---|---:|
| Total Revenue | 2,297,200.86 |
| Total Profit | 286,397.02 |
| Total Orders | 5,009 |
| Unique Customers | 793 |
| Unique Products | 1,862 |
| Total Units Sold | 37,873 |
| Profit Margin | 12.47% |
| Average Order Value | 458.61 |
| Revenue per Customer | 2,896.85 |
| Average Discount | 15.62% |
| Loss-Making Records | 1,871 |
| Loss-Making Record Rate | 18.72% |

*Monetary values are reported in the dataset's original units.*

## Data Quality Assessment

| Validation Check | Result |
|---|---:|
| Missing Values | 0 |
| Exact Duplicate Records | 0 |
| Potential Duplicate Groups | 1 |
| Invalid Dates | 0 |
| Invalid Shipping Dates | 0 |
| Negative Sales Records | 0 |
| Invalid Quantity Records | 0 |
| Invalid Discount Records | 0 |
| Validation Checks Passed | 16/16 |

Potential duplicate records were flagged and retained because their transaction-level validity could not be independently confirmed.

## Project Workflow

1. Business problem identification
2. Dataset selection
3. Data dictionary creation
4. Data quality assessment
5. Data cleaning and preprocessing
6. Exploratory data analysis
7. Feature engineering
8. Business KPI calculation
9. SQLite and SQL analytics
10. Power BI dashboard development
11. Business insights and recommendations

## Key Business Insights

- Technology generated the highest category revenue.
- Furniture recorded a relatively low profit margin of 2.49%.
- The West region generated the highest regional revenue.
- The Consumer segment contributed approximately 50.56% of total revenue.
- November 2017 recorded the highest monthly revenue.
- Discounts above 20% were associated with substantial net losses.
- Approximately 18.72% of transaction records were loss-making.

Discount findings represent observed associations, not proven causal relationships.

## Visualizations

### Monthly Sales Trend

![Monthly Sales Trend](dataset/visualizations/monthly_sales_trend.png)

### Category Sales

![Category Sales](dataset/visualizations/category_sales.png)

### Regional Sales

![Regional Sales](dataset/visualizations/regional_sales.png)

## Power BI Dashboard

The locally developed Power BI dashboard contains two analytical pages:

### Page 1 – Executive Dashboard

- Revenue and profitability KPIs
- Monthly sales trends
- Category-wise sales analysis
- Regional sales analysis

### Page 2 – Profitability & Customer Analysis

- Average order value
- Revenue per customer
- Discount analysis
- Category and segment profitability
- Profit status distribution
- Loss-making transaction analysis

## Project Structure

```text
InsightIQ/
├── dataset/
│   ├── database/
│   │   └── insightiq_queries.sql
│   ├── docs/
│   │   └── InsightIQ_Data_Dictionary.xlsx
│   ├── reports/
│   │   └── sql/
│   ├── visualizations/
│   │   ├── monthly_sales_trend.png
│   │   ├── category_sales.png
│   │   └── regional_sales.png
│   └── InsightIQ_Week1_Public.ipynb
├── docs/
│   └── InsightIQ_Project_Planning.docx
├── .gitignore
└── README.md
```

## How to Run Locally

Install the required Python libraries:

```bash
pip install pandas numpy matplotlib seaborn openpyxl notebook
```

Download the dataset from the original Kaggle source after reviewing its usage terms.

Create the required data directory and place the CSV file at:

```text
dataset/data/Sample - Superstore.csv
```

Navigate to the dataset directory:

```bash
cd dataset
jupyter notebook
```

Open `InsightIQ_Week1_Public.ipynb`, review the file paths, and execute the cells sequentially.

## Business Recommendations

- Review discount policies for loss-making products.
- Investigate low-margin Furniture transactions.
- Improve profitability monitoring across regions.
- Evaluate opportunities within profitable customer segments.
- Use periodic KPI reviews to support business decisions.

## Project Limitations

- Analysis is based on historical retail sales data.
- Results depend on the quality of the source dataset.
- Discount associations do not establish causality.
- The project does not currently provide sales forecasting.
- Raw data, database files and Power BI files are excluded from public version control pending data-sharing review.

## Future Enhancements

- Interactive Streamlit web application
- Dynamic CSV dataset upload
- Automated data quality reports
- Sales forecasting
- Advanced customer segmentation
- Cloud deployment

## Project Status

| Module | Status |
|---|---|
| Project Planning | Completed |
| Data Dictionary | Completed |
| Python Analytics | Completed |
| SQL Analytics | Completed |
| Power BI Dashboard | Developed locally |
| GitHub Repository | Created |
| Streamlit Application | Pending |
| Cloud Deployment | Pending |

## Acknowledgement

Developed as part of the ReadyNest Corp Data Analytics Internship – Winter 2026–27.

## Author

**Nitish Raj**

Data Analytics Intern | BCA AI & ML

[GitHub Profile](https://github.com/devnitishraj)
