# Sales Data Analysis Dashboard

## Project Overview
An interactive Python application that loads sales data from a CSV file, cleans it, performs exploratory data analysis, creates visualizations, and generates business insights automatically. The results are shown in a Streamlit dashboard.

## Objectives
- Import and display sales datasets from CSV files.
- Clean data by handling missing values, duplicates, and incorrect formats.
- Calculate key metrics such as revenue, orders, and average order value.
- Identify best-selling products, top categories, and sales trends.
- Present findings through clear charts and automatically generated insights.

## Technologies Used
- **Python**: core language
- **Pandas**: data loading, cleaning, and aggregation
- **NumPy**: numerical operations
- **Matplotlib and Seaborn**: charts
- **Streamlit**: interactive web dashboard

## Features
- CSV upload, or use of the built-in sample dataset
- Data cleaning report (duplicates, invalid rows, missing values)
- KPI cards: total revenue, orders, units sold, average order value, profit (if cost data exists)
- Charts: monthly trend, top products, category share, regional comparison, revenue vs profit
- Sidebar filters for year, region, and category
- Sales tables for monthly, yearly, product, category, and region views
- Automatic business insights and improvement areas
- Download of the filtered clean data

## Project Structure
```
Sales_Data_Analysis/
├── app.py
├── data/sales_data.csv
├── analysis/
│   ├── __init__.py
│   ├── data_cleaning.py
│   ├── data_analysis.py
│   └── visualization.py
├── requirements.txt
└── README.md
```

## Installation

1. Make sure Python 3.10+ is installed.
2. Open the project folder in VS Code and open the terminal.
3. Create a virtual environment:
   ```powershell
   python -m venv venv
   ```
4. Activate it:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
5. Install the dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## How to Run

```powershell
streamlit run app.py
```

Your browser opens at `http://localhost:8501`. To use your own data, upload a CSV with these columns: `Order_ID, Order_Date, Product, Category, Region, Quantity, Unit_Price` (and optionally `Unit_Cost` for profit analysis).

## Sample Output
- **Cleaning report on the sample data:** 64 raw rows, 1 duplicate removed, 2 invalid rows removed (an impossible date and a text quantity), leaving 61 clean rows. One blank region is labelled "Unknown" instead of being dropped.
- **Dashboard:** KPI cards, five chart tabs, analysis tables, and highlight and improvement messages.

*Tip: add screenshots of your dashboard to a `screenshots/` folder and link them here.*

## Future Enhancements
- Add forecasting with a simple time-series model
- Support multiple currencies
- Add interactive Plotly charts
- Export a PDF report
- Connect to a SQL database
- Add user login for private datasets

## Author
Final-year B.Tech student | Aspiring Data Analyst
