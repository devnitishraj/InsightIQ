
# InsightIQ – Business Intelligence & Sales Analytics Platform

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?logo=powerbi&logoColor=black)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Week_1_Deployed-success)

## Live Application

**[Launch InsightIQ](https://insightiq-nitish.streamlit.app/)**

InsightIQ is deployed on Streamlit Community Cloud as an interactive business intelligence and sales analytics application.

Upload a Superstore-compatible CSV file to explore business KPIs, sales trends, profitability, customer segments and downloadable analytical reports.

---

## Project Overview

InsightIQ is an end-to-end business intelligence and sales analytics platform developed as part of the ReadyNest Corp Data Analytics Internship – Winter 2026–27.

The project transforms raw retail sales data into actionable business insights through data cleaning, validation, exploratory data analysis, feature engineering, SQL analytics, KPI calculations, interactive Power BI dashboards and a dynamic Streamlit application.

The current version focuses on descriptive and diagnostic analytics to support data-driven business decision-making.

---

## Developer

| Information | Details |
|---|---|
| Name | Nitish Raj |
| Degree | BCA – Artificial Intelligence & Machine Learning |
| University | CGC University Mohali |
| Organization | ReadyNest Corp |
| Role | Data Analytics Intern |
| Program | Winter Internship 2026–27 |
| Project | InsightIQ |
| Phase | Week 1 – Analytics Prototype |

---

## Business Problem

Retail businesses generate large volumes of transactional data, but raw sales records alone do not provide sufficient visibility into business performance.

High revenue does not necessarily indicate high profitability. Businesses need to identify underperforming products, regional differences, customer purchasing patterns and discount-related losses.

InsightIQ addresses these challenges by converting transactional data into structured reports, interactive dashboards and measurable business performance indicators.

---

## Project Objectives

- Analyze historical retail sales performance.
- Identify monthly revenue and profitability trends.
- Evaluate product category performance.
- Compare regional business performance.
- Analyze customer segments and purchasing patterns.
- Examine the relationship between discounts and profitability.
- Identify loss-making sales records.
- Develop interactive business intelligence dashboards.
- Automate data quality checks and KPI calculations.
- Generate downloadable analytical reports.

---

## Key Business Questions

1. How does revenue change over time?
2. Which product categories generate the highest revenue and profit?
3. Which geographical regions perform best?
4. Which customer segments contribute most to business performance?
5. How are discount levels associated with profitability and loss-making transactions?

---

## Dataset Information

| Attribute | Details |
|---|---|
| Dataset | Sample Superstore |
| Source | Kaggle |
| Domain | Retail Sales Analytics |
| Original Records | 9,994 |
| Original Columns | 21 |
| Processed Columns | 31 |
| Time Period | 2014–2017 |
| Unique Orders | 5,009 |
| Unique Customers | 793 |
| Unique Products | 1,862 |
| File Format | CSV |

**Dataset Source:**

https://www.kaggle.com/datasets/vivek468/superstore-dataset-final

Monetary values are presented in the original dataset's currency units.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and application development |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| SQL | Structured data querying |
| SQLite | Relational database management |
| Jupyter Notebook | Exploratory data analysis |
| Matplotlib | Statistical visualization |
| Seaborn | Exploratory visualizations |
| Plotly | Interactive web visualizations |
| Microsoft Power BI | Business intelligence dashboards |
| DAX | Business measures and KPI calculations |
| Microsoft Excel | Data dictionary and reporting |
| OpenPyXL | Excel report generation |
| Streamlit | Interactive web application |
| Git | Version control |
| GitHub | Source code management |
| Streamlit Community Cloud | Application deployment |

---

## Project Architecture

```mermaid
flowchart TD
    A[Raw Retail Sales Dataset] --> B[Data Loading]
    B --> C[Data Quality Assessment]
    C --> D[Data Cleaning and Validation]
    D --> E[Feature Engineering]
    E --> F[Exploratory Data Analysis]
    E --> G[SQLite Database]
    F --> H[Business KPI Calculations]
    G --> H
    H --> I[Power BI Dashboard]
    H --> J[Streamlit Application]
    H --> K[Analytical Reports]
    J --> L[Cloud Deployment]
```

---

## Project Structure

```text
InsightIQ/
│
├── dataset/
│   ├── data/
│   │   └── processed/
│   │
│   ├── database/
│   │
│   ├── docs/
│   │   └── InsightIQ_Data_Dictionary.xlsx
│   │
│   ├── reports/
│   │   ├── data_quality_report.csv
│   │   ├── category_analysis.csv
│   │   ├── region_analysis.csv
│   │   ├── segment_analysis.csv
│   │   ├── monthly_analysis.csv
│   │   ├── discount_analysis.csv
│   │   ├── kpi_summary.csv
│   │   └── InsightIQ_PowerBI_Dashboard.pdf
│   │
│   ├── visualizations/
│   │   ├── monthly_sales_trend.png
│   │   ├── category_sales.png
│   │   └── regional_sales.png
│   │
│   └── InsightIQ_Week1_Public.ipynb
│
├── docs/
│   └── InsightIQ_Project_Planning.docx
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

The structure represents the project workspace. Raw datasets, local databases, intermediate files and other data-containing artifacts may be excluded from the public repository.

---

## Data Analytics Methodology

### 1. Project Planning

- Business problem identification
- Business questions and objectives
- KPI definition
- Project scope and timeline
- Analytical methodology

### 2. Data Collection

- Real-world retail sales dataset selection
- Dataset source identification
- Dataset structure examination
- Data dictionary preparation

### 3. Data Cleaning and Validation

- Missing value detection
- Duplicate record identification
- Data type validation
- Date format conversion
- Shipping date validation
- Sales and quantity validation
- Discount range validation
- Potential duplicate identification

### 4. Feature Engineering

The following analytical features were developed:

- Order Year
- Order Month
- Month Name
- Order Quarter
- Year Month
- Shipping Days
- Profit Margin Percentage
- Profit Status
- Discount Group
- Potential Duplicate Indicator

### 5. Exploratory Data Analysis

- Monthly sales analysis
- Product category analysis
- Regional sales analysis
- Customer segment analysis
- Profitability analysis
- Discount analysis
- Loss-making record analysis
- Correlation analysis

### 6. SQL Integration

- SQLite database creation
- Structured sales table
- Data storage and retrieval
- SQL-based analytical queries
- Business KPI aggregation

### 7. Business Intelligence

- Interactive Power BI dashboards
- Business performance measures
- Visual KPI monitoring
- Regional and category comparisons
- Profitability analysis

### 8. Application Development

- Dynamic CSV upload
- Automated data quality assessment
- Interactive KPI calculations
- Business filters
- Analytical visualizations
- Downloadable reports
- Streamlit cloud deployment

---

## Data Quality Assessment

| Validation Check | Result |
|---|---:|
| Total Records | 9,994 |
| Missing Values | 0 |
| Exact Duplicate Records | 0 |
| Invalid Dates | 0 |
| Invalid Shipping Dates | 0 |
| Negative Sales Records | 0 |
| Invalid Quantity Records | 0 |
| Invalid Discount Records | 0 |
| Potential Duplicate Groups | 1 |
| Records Retained | 9,994 |

The potential duplicate records were flagged and retained because supporting transaction documentation was unavailable to confirm whether they represented erroneous duplication.

---

## Business Performance KPIs

| KPI | Value |
|---|---:|
| Total Records | 9,994 |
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
| Loss Record Rate | 18.72% |

These results represent the complete reference Superstore dataset without additional business filters.

---

## KPI Calculation Logic

| KPI | Calculation |
|---|---|
| Total Revenue | SUM(Sales) |
| Total Profit | SUM(Profit) |
| Total Orders | DISTINCTCOUNT(Order ID) |
| Unique Customers | DISTINCTCOUNT(Customer ID) |
| Unique Products | DISTINCTCOUNT(Product ID) |
| Total Units Sold | SUM(Quantity) |
| Profit Margin | Total Profit / Total Revenue × 100 |
| Average Order Value | Total Revenue / Total Orders |
| Revenue per Customer | Total Revenue / Unique Customers |
| Average Discount | MEAN(Discount) × 100 |
| Loss-Making Records | COUNT of records where Profit < 0 |
| Loss Record Rate | Loss-Making Records / Total Records × 100 |

---

## Product Category Analysis

| Category | Revenue | Profit | Profit Margin |
|---|---:|---:|---:|
| Technology | 836,154.03 | 145,454.95 | 17.40% |
| Furniture | 741,999.80 | 18,451.27 | 2.49% |
| Office Supplies | 719,047.03 | 122,490.80 | 17.04% |

### Key Observation

Technology generated the highest revenue and profit, while Furniture generated substantial revenue but maintained a significantly lower profit margin.

---

## Regional Performance Analysis

| Region | Revenue | Profit |
|---|---:|---:|
| West | 725,457.82 | 108,418.45 |
| East | 678,781.24 | 91,522.78 |
| Central | 501,239.89 | 39,706.36 |
| South | 391,721.90 | 46,749.43 |

### Key Observation

West was the highest revenue-generating and most profitable region in the reference dataset.

---

## Customer Segment Analysis

| Segment | Revenue | Profit |
|---|---:|---:|
| Consumer | 1,161,401.34 | 134,119.21 |
| Corporate | 706,146.37 | 91,979.13 |
| Home Office | 429,653.15 | 60,298.68 |

### Key Observation

The Consumer segment contributed the highest total revenue and profit, while Home Office achieved the highest profit margin among the three customer segments.

---

## Profitability Analysis

| Profit Status | Records | Percentage |
|---|---:|---:|
| Profitable | 8,058 | 80.63% |
| Loss-Making | 1,871 | 18.72% |
| Break-Even | 65 | 0.65% |
| Total | 9,994 | 100.00% |

Approximately 18.72% of sales records generated negative profit, highlighting opportunities for improved pricing, discount management and product-level profitability analysis.

---

## Discount Analysis

| Discount Group | Total Profit |
|---|---:|
| No Discount | 320,987.60 |
| Low Discount | 9,029.18 |
| Moderate Discount | 91,756.30 |
| High Discount | -35,817.47 |
| Very High Discount | -99,558.59 |

Higher discount groups were associated with substantial net losses.

Discounts above 20% generated a combined net loss of approximately 135,376.06 in the reference dataset.

These findings demonstrate an association between discount levels and profitability, rather than establishing a causal relationship.

---

## Power BI Dashboard

The project includes a two-page interactive Microsoft Power BI dashboard designed for executive reporting and detailed business performance analysis.

### Page 1 – Executive Dashboard

Features:

- Total Revenue
- Total Profit
- Profit Margin
- Total Orders
- Total Customers
- Total Units Sold
- Monthly Revenue Trend
- Revenue by Product Category
- Revenue by Region
- Year, Region, Category and Segment Filters

### Page 2 – Profitability & Customer Analysis

Features:

- Average Order Value
- Revenue per Customer
- Average Discount
- Loss-Making Records
- Loss Record Rate
- Profit by Product Category
- Profit by Customer Segment
- Profit by Discount Group
- Profit Status Distribution
- Profitability Summary Table

### Dashboard Report

**[View Power BI Dashboard PDF](dataset/reports/InsightIQ_PowerBI_Dashboard.pdf)**

The PDF provides a static preview of both dashboard pages. Interactive filtering is available in the original Power BI report.

---

## Streamlit Web Application

InsightIQ provides a dynamic analytics interface that recalculates business metrics based on uploaded Superstore-compatible sales data and selected filters.

### Application Features

- Dynamic CSV file upload
- Automated data quality checks
- Required column validation
- Business performance KPIs
- Interactive analytical charts
- Year, region and category filters
- Sales performance analysis
- Profitability analysis
- Customer segment analysis
- Downloadable analytical reports
- Cloud-based accessibility

### Application Modules

| Module | Functionality |
|---|---|
| Overview | Business KPIs and performance summary |
| Data Quality | Data validation and quality assessment |
| Sales Analytics | Monthly, regional and category analysis |
| Profitability | Profit margins, discount analysis and loss records |
| Customer Analytics | Customer metrics and segment performance |
| Reports | Downloadable analytical reports |

---

## Downloadable Reports

The application provides analytical report downloads, including:

- KPI Summary
- Monthly Sales Analysis
- Category Analysis
- Regional Analysis
- Customer Segment Analysis
- Discount Group Analysis
- Profit Status Analysis
- Data Quality Report

---

## Key Business Insights

1. Technology was the strongest product category in terms of revenue and profit.

2. Furniture contributed significant revenue but achieved a comparatively low profit margin of 2.49%.

3. West was the highest revenue-generating region.

4. The Consumer segment contributed more than half of total revenue.

5. Higher discount groups were associated with substantial profitability losses.

6. Approximately 18.72% of sales records were loss-making.

7. November 2017 recorded the highest monthly revenue in the reference dataset.

8. Historical sales patterns indicate stronger revenue performance during several year-end periods.

---

## Business Recommendations

- Investigate the underlying causes of low Furniture profitability.
- Review high-discount pricing strategies.
- Prioritize profitable products and customer segments.
- Examine successful business practices in the West region.
- Monitor loss-making transactions regularly.
- Evaluate regional differences in profit margins.
- Use historical sales patterns to support inventory and promotional planning.

---

## Installation and Local Setup

### Prerequisites

- Python 3
- Git
- pip
- Internet connection for dependency installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/devnitishraj/InsightIQ.git
```

### Step 2: Open the Project Directory

```bash
cd InsightIQ
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

### Step 5: Upload Dataset

Download the Superstore dataset from the referenced Kaggle source and upload the CSV file through the application sidebar.

The application will process the compatible dataset and generate analytical results.

---

## Functional Testing

| Test Case | Status |
|---|---|
| CSV Upload | Passed |
| KPI Calculations | Passed |
| Data Quality Analysis | Passed |
| Sales Visualizations | Passed |
| Profitability Analysis | Passed |
| Customer Analytics | Passed |
| Regional Filter Functionality | Passed |
| KPI Report Download | Passed |
| Streamlit Deployment | Passed |

Testing was performed using the reference Superstore dataset. Additional edge-case and cross-dataset testing is planned.

---

## Week 1 Deliverables

- [x] Project planning document
- [x] Development tools setup
- [x] GitHub repository setup
- [x] Dataset selection
- [x] Data dictionary preparation
- [x] Python data quality assessment
- [x] Exploratory data analysis
- [x] Business KPI calculations
- [x] SQLite database integration
- [x] Initial dashboard prototype
- [x] Power BI dashboard development
- [x] Streamlit application development
- [x] Cloud deployment
- [x] Project documentation

---

## Project Limitations

- The reference dataset contains historical sales data from 2014 to 2017.
- The application currently requires a Superstore-compatible CSV structure.
- The current prototype focuses on descriptive and diagnostic analytics.
- Discount analysis identifies associations and does not establish causation.
- The application does not currently include live database synchronization.
- Predictive analytics and forecasting are not implemented in the current version.
- Monetary values use the source dataset's currency units.

---

## Future Enhancements

- Machine learning-based sales forecasting
- Predictive profitability analytics
- RFM customer segmentation
- Advanced customer behavior analysis
- Automated business recommendations
- Enhanced interactive dashboard design
- Multi-dataset schema mapping
- Advanced data quality monitoring
- Automated PDF report generation
- Database connectivity enhancements

---

## Project Status

**Week 1 Analytics Prototype – Implemented and Deployed**

The current version provides an end-to-end analytical workflow covering data preparation, business intelligence, exploratory analysis, KPI monitoring, interactive dashboards and cloud-based reporting.

---

## Learning Outcomes

Through this project, I developed practical experience in:

- Data cleaning and preprocessing
- Exploratory data analysis
- Feature engineering
- SQL and database integration
- Business KPI development
- Data visualization
- Power BI and DAX
- Interactive application development
- Git and GitHub
- Cloud deployment
- Technical documentation
- Business-oriented analytical thinking

---

## Acknowledgements

- ReadyNest Corp – Data Analytics Internship
- CGC University Mohali
- Kaggle – Superstore Dataset
- Python and open-source data analytics communities

---

## Author

**Nitish Raj**

BCA – Artificial Intelligence & Machine Learning  
CGC University Mohali  
Data Analytics Intern – ReadyNest Corp

**GitHub:** https://github.com/devnitishraj

**Project Repository:** https://github.com/devnitishraj/InsightIQ

**Live Application:** https://insightiq-nitish.streamlit.app/

---

*InsightIQ – Transforming Raw Data into Actionable Business Intelligence.*
