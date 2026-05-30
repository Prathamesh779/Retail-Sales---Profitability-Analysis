<div align="center">

<img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Pandas-Data%20Wrangling-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
<img src="https://img.shields.io/badge/Matplotlib-Visualization-11557c?style=for-the-badge&logo=matplotlib&logoColor=white"/>
<img src="https://img.shields.io/badge/Seaborn-Statistical%20Plots-4C72B0?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Status-Complete-2ea44f?style=for-the-badge"/>

# 🛒 Retail Sales & Profitability Analysis

### End-to-end Python analysis uncovering revenue drivers, profit leaks, and growth opportunities from retail transaction data.

</div>

---

## 📌 Project Overview

This project performs a comprehensive **Exploratory Data Analysis (EDA)** and **profitability deep-dive** on a retail dataset. By combining rigorous data cleaning, statistical analysis, and rich visualizations, the project surfaces actionable business insights around product performance, regional trends, customer segments, and discount impact.

> **Goal:** Transform raw transaction records into a clear strategic picture — identifying what's driving profit, what's costing it, and where the biggest opportunities lie.

---

## 🗂️ Repository Structure

```
Retail-Sales---Profitability-Analysis/
│
├── 📁 code/              # Python analysis scripts & Jupyter notebooks
├── 📁 data/              # Raw and cleaned datasets (CSV)
├── 📁 insights/          # Written summaries and key findings
├── 📁 visuals/           # Generated charts, plots, and dashboards
└── 📄 README.md
```

---

## 🔍 Analysis Modules

### 1. 🧹 Data Cleaning & Preprocessing
- Handled missing values, duplicate records, and inconsistent formatting
- Parsed date columns and engineered time-based features (month, quarter, year)
- Computed derived metrics: **Profit Margin %**, **Discount Impact**, **Revenue per Order**

### 2. 📊 Exploratory Data Analysis
- Distribution analysis of sales, profit, quantity, and discount variables
- Correlation heatmaps to identify relationships between key metrics
- Outlier detection using IQR method

### 3. 🏷️ Category & Sub-Category Performance
- Top and bottom performing product categories by revenue and profit
- Sub-category profitability breakdown
- Identification of loss-making product lines

### 4. 🌍 Regional & Segment Analysis
- Sales and profit performance mapped by region and state
- Customer segment comparison (Consumer, Corporate, Home Office)
- Regional discount pattern analysis

### 5. 📅 Time-Series Trends
- Monthly and quarterly revenue and profit trends
- Seasonal sales patterns and year-over-year growth
- Anomaly detection in time-series data

### 6. 💸 Discount & Profitability Impact
- Quantified the relationship between discount % and profit margin
- Identified discount thresholds that turn profitable orders into losses
- Product-level discount sensitivity analysis

---

## 📈 Key Findings

| Insight | Finding |
|---|---|
| 🏆 Most Profitable Category | Technology — highest profit margins |
| 📉 Loss-Making Sub-Category | Tables, Bookcases — negative margins despite high sales |
| 🌎 Top Performing Region | West Region dominates revenue |
| 🎯 Sweet Spot Discount | Orders with >20% discount frequently turn unprofitable |
| 📆 Peak Sales Period | Q4 (November–December) drives disproportionate revenue |
| 👤 Most Valuable Segment | Corporate customers yield highest average order value |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| `Python 3.10+` | Core language |
| `Pandas` | Data manipulation and aggregation |
| `NumPy` | Numerical computations |
| `Matplotlib` | Base visualizations |
| `Seaborn` | Statistical and heatmap plots |
| `Jupyter Notebook` | Interactive analysis environment |

---

## 🚀 Getting Started

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn jupyter
```

### Run the Analysis
```bash
# Clone the repository
git clone https://github.com/Prathamesh779/Retail-Sales---Profitability-Analysis.git
cd Retail-Sales---Profitability-Analysis

# Launch Jupyter
jupyter notebook code/
```

---

## 📸 Sample Visuals

> Charts and plots are stored in the `/visuals` folder. Key outputs include:

- **Profit by Sub-Category** — horizontal bar chart showing margin leaders and laggards
- **Sales Trend Over Time** — line chart with quarterly annotations
- **Discount vs. Profit Scatter** — reveals the profitability cliff beyond 20% discount
- **Regional Heatmap** — choropleth-style state-level profit performance
- **Category Revenue Mix** — pie/donut chart of revenue contribution

---

## 💡 Business Recommendations

1. **Discontinue or reprice Tables & Bookcases** — these sub-categories consistently generate losses even without discounts.
2. **Cap discount policy at 15–20%** — statistical evidence shows profit turns negative beyond this threshold.
3. **Double down on Technology** — highest margins; marketing investment here yields the best ROI.
4. **Expand in the West** — strongest region; logistics and inventory priority.
5. **Q4 Campaign Planning** — pre-position inventory and staffing for the seasonal demand spike.

---

## 📁 Dataset

The dataset used is the classic **Superstore Sales** dataset, a widely-used retail analytics benchmark containing ~10,000 orders across product categories, customer segments, and US regions.

| Field | Description |
|---|---|
| `Order ID` | Unique transaction identifier |
| `Order Date` | Date the order was placed |
| `Category / Sub-Category` | Product hierarchy |
| `Sales` | Revenue generated |
| `Profit` | Net profit after costs |
| `Discount` | Discount applied (%) |
| `Region / State` | Geographic location |
| `Segment` | Customer type |

---

## 🤝 Connect

**Prathamesh** — Data Analyst | Python | EDA | Business Intelligence

[![GitHub](https://img.shields.io/badge/GitHub-Prathamesh779-181717?style=flat-square&logo=github)](https://github.com/Prathamesh779)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin)](https://linkedin.com/in/prathamesh779)

---

<div align="center">

⭐ **If this project helped you, please give it a star!** ⭐

*Built with curiosity and data*

</div>
