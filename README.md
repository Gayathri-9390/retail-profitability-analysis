# Retail Profitability Analysis – Where Do Discounts Destroy Margin?

An end-to-end retail data analytics project analyzing **9,994 order lines** using Python, SQL, and Power BI. The project explores sales performance, discount impact, product profitability, and regional business performance.

## Project Overview

Retail businesses need to understand not only how much they sell, but also how much profit they actually generate.

This project analyzes the Sample Superstore dataset to identify:
- Which product categories and subcategories generate the highest profit?
- At what discount levels does profitability decline?
- Which regions and customer segments perform best?
- Are sales growth and profit growth moving together?
- Which products are generating losses?

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data cleaning, analysis, and visualization |
| Pandas | Data manipulation |
| Matplotlib | Data visualization |
| SQL | Business queries and profitability analysis |
| SQLite | Database management |
| Power BI | Interactive dashboard development |
| DAX | Business metrics and calculations |

## Dataset Information

- **Dataset:** Sample Superstore
- **Source:** Tableau Sample Superstore dataset (public mirrors on GitHub/Kaggle)
- **Period:** January 2015 – December 2018
- **Raw records:** 10,800
- **Clean records:** 9,994
- **Corrupt records removed:** 806

### Data Cleaning

The original public dataset contained 806 corrupt rows, including transposed header fragments and rows with missing measure values.

Using Python and Pandas, the data was cleaned and validated. Duplicate records, missing values, and date fields were also checked.

The final dataset contains **9,994 valid order lines**.

## Project Workflow

### 1. Python – Data Cleaning and Exploratory Analysis

Used Python and Pandas to:
- Load and inspect the dataset.
- Identify and remove corrupt records.
- Validate dates and numerical columns.
- Check duplicates and missing values.
- Calculate sales, profit, and profit margins.
- Analyze category, subcategory, region, and discount performance.
- Generate four visualizations.

### 2. SQL – Business Analysis

Used SQLite to answer eight business questions:

1. What are the overall sales, profit, and order KPIs?
2. Which categories and subcategories are most profitable?
3. How do different discount levels affect profit?
4. How many order lines are loss-making?
5. Which regions generate the highest profit margins?
6. How do monthly sales and profit trends change?
7. Which products generate the highest losses?
8. Which customer segments perform best?

All eight SQL queries were executed and verified against the cleaned dataset.

### 3. Python – Visualizations

Generated four charts:

| Chart | Description |
|---|---|
| `monthly_trend.png` | Monthly sales and profit trends |
| `discount_vs_profit.png` | Discount impact on profitability |
| `profit_margin_by_subcategory.png` | Profit margin by subcategory |
| `region_performance.png` | Regional profitability comparison |

### 4. Power BI – Interactive Dashboard

Developed a two-page dashboard.

**Page 1 – Retail Sales and Profitability Analysis**
- Total Sales
- Total Profit
- Profit Margin
- Average Discount
- Monthly Sales and Profit Trends
- Subcategory Profitability
- Average Profit by Discount Bin
- Loss Rate
- Top Loss-Making Products
- Region, Category, and Segment slicers

**Page 2 – Regional Performance Analysis**
- Region-wise profitability
- Region and category comparison matrix
- Regional profit margin comparison
- Central Region profit improvement opportunity
- Key business insights

## Key Business Findings

### 1. Overall Business Performance

| Metric | Result |
|---|---:|
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Profit Margin | 12.47% |
| Total Orders | 5,009 |
| Total Customers | 793 |
| Average Discount | 15.62% |

The business generated approximately **$2.30 million in sales**, but its overall profit margin was only 12.47%.

### 2. Discount Impact on Profitability

| Discount Range | Average Profit per Line | Loss-Making Lines |
|---|---:|---:|
| 0% | $66.90 | 0% |
| 1–10% | $96.06 | 4.3% |
| 11–20% | $24.74 | 14.0% |
| 21–30% | -$45.68 | 91.6% |
| 31–80% | -$107.21 | 97.8% |

**Key insight:** Higher discount ranges are strongly associated with loss-making order lines.

- 1,871 order lines (18.7%) generated losses.
- Total loss from these lines was approximately $156,131.
- Loss-making lines had an average discount of 48.1%.
- Profitable lines had an average discount of 8.1%.

### 3. Category Profitability

| Category | Profit Margin |
|---|---:|
| Furniture | 2.49% |
| Office Supplies | 17.04% |
| Technology | 17.40% |

**Key insight:** Technology and Office Supplies generated stronger margins than Furniture.

### 4. Regional Performance

| Region | Profit Margin |
|---|---:|
| West | 14.94% |
| East | 13.48% |
| South | 11.93% |
| Central | 7.92% |

**Key insight:** West had the highest profit margin, while Central had the lowest.

If Central achieved the West region's profit margin, the estimated additional profit opportunity would be approximately **$35,200**.

### 5. Subcategory Performance

- Tables: -8.56%
- Bookcases: -3.02%
- Supplies: -2.55%
- Labels: 44.42%
- Paper: 43.39%
- Envelopes: 42.27%

**Key insight:** Tables, Bookcases, and Supplies were loss-making subcategories, while Labels, Paper, and Envelopes generated strong margins.

## Business Recommendations

1. Review high-discount orders before approving additional discounts.
2. Investigate loss-making products and subcategories.
3. Improve profitability in the Central region.
4. Focus on products and categories with stronger profit margins.
5. Monitor profit margins alongside sales growth.

## Project Structure

```text
retail-profitability-analysis/
│
├── data/
│   └── superstore.csv
│
├── images/
│   ├── monthly_trend.png
│   ├── discount_vs_profit.png
│   ├── profit_margin_by_subcategory.png
│   └── region_performance.png
│
├── powerbi/
│   ├── POWERBI_GUIDE.md
│   └── powerbi_project.pbix
│
├── python/
│   └── analysis.py
│
├── sql/
│   └── analysis.sql
│
├── README.md
└── LICENSE
```

## How to Run the Project

### Step 1: Clone the repository

```bash
git clone <your-github-repository-url>
cd retail-profitability-analysis
```

### Step 2: Install Python libraries

```bash
pip install pandas matplotlib
```

### Step 3: Run Python analysis

```bash
python python/analysis.py
```

### Step 4: Run SQL analysis

Load the cleaned dataset into SQLite and execute the queries in:

```text
sql/analysis.sql
```

### Step 5: Open the Power BI dashboard

Open `powerbi/powerbi_project.pbix` using Power BI Desktop.

## Project Deliverables

- Python data cleaning and analysis script.
- SQL file containing eight business queries.
- Four Python-generated visualizations.
- Power BI interactive dashboard.
- Documentation of business findings and recommendations.

## Skills Demonstrated

Python | Pandas | SQL | SQLite | Power BI | DAX | Data Cleaning | Exploratory Data Analysis | Data Visualization | Business Intelligence | Data Storytelling

## Author

**Gayathri Kadiyala**

GitHub: (https://github.com/Gayathri-9390/)
