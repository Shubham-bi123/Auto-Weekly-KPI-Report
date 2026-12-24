# 📊 Auto Weekly KPI Report Dashboard

An interactive Business Intelligence dashboard built using Python, Pandas, Plotly, and Streamlit to analyze business performance and generate automated weekly KPI reports.

## 🚀 Project Overview

The Auto Weekly KPI Report Dashboard analyzes Superstore sales data and provides insights into revenue, profit, orders, customers, and product performance.

It helps users monitor business performance through interactive visualizations, weekly comparisons, and downloadable reports.

## 🎯 Key Features

- **Business Overview:** Total Revenue, Total Profit, Total Orders, Total Customers, Quantity Sold, and Average Order Value.
- **Revenue Gauge:** Compare actual revenue against a customizable target.
- **Regional Analysis:** Analyze sales performance across regions.
- **Category Analysis:** Compare sales and profit by product category.
- **Sub-Category Analysis:** Identify top-performing product sub-categories.
- **Monthly Performance:** Analyze monthly sales and profit.
- **Weekly KPI Analysis:** Track weekly revenue, profit, and orders.
- **Sales Heatmap:** Explore sales performance by month and weekday.
- **Interactive Filters:** Filter data by date, region, category, and customer segment.
- **Report Downloads:** Download weekly KPI data as CSV and the PDF report.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- Matplotlib
- ReportLab

## 📂 Project Structure

```text
Auto_Weekly_KPI_Report/
│
├── data/
│   ├── raw/
│   │   └── Sample_Superstore.csv
│   │
│   └── processed/
│       └── cleaned_superstore.csv
│
├── reports/
│   ├── weekly_kpi_report.csv
│   ├── weekly_comparison_report.csv
│   └── Weekly_KPI_Report.pdf
│
├── src/
│   ├── data_cleaning.py
│   ├── kpi_calculation.py
│   ├── weekly_comparison.py
│   └── report_generator.py
│
├── app.py
├── requirements.txt
└── README.md
```

## 📈 Key Business Metrics

| KPI | Value |
|---|---:|
| Total Revenue | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Total Orders | 5,009 |
| Total Customers | 793 |
| Quantity Sold | 37,873 |
| Average Order Value | $458.61 |

*These figures represent the original full dataset. Dashboard figures change when filters are applied.*

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Auto_Weekly_KPI_Report
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser at:

`http://localhost:8501`

## 📊 Dashboard Preview

Add your dashboard screenshot here:

```markdown