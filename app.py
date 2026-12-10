"""
app.py
------
Main Streamlit dashboard for the Sales Data Analysis project.
Run it with:  streamlit run app.py
"""

import os

import matplotlib.pyplot as plt
import streamlit as st

from analysis.data_cleaning import load_csv, clean_data, REQUIRED_COLUMNS
from analysis.data_analysis import (
    calculate_kpis,
    product_performance,
    category_performance,
    region_performance,
    monthly_sales,
    yearly_sales,
    generate_insights,
    format_currency,
)
from analysis.visualization import (
    plot_monthly_trend,
    plot_top_products,
    plot_category_pie,
    plot_region_comparison,
    plot_revenue_analysis,
)

# ---------- Page setup ----------
st.set_page_config(page_title="Sales Data Analysis", page_icon="📊", layout="wide")

# Folder where app.py lives, so the sample file is found no matter where you run the command
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAMPLE_DATA_PATH = os.path.join(BASE_DIR, "data", "sales_data.csv")


def show_chart(fig):
    """Display a matplotlib figure in Streamlit, then close it to free memory."""
    st.pyplot(fig)
    plt.close(fig)


# ---------- Title ----------
st.title("📊 Sales Data Analysis Dashboard")
st.write("Upload your own sales CSV file, or explore the built-in sample dataset.")

# ---------- Sidebar: data source ----------
st.sidebar.header("1. Data Source")
uploaded_file = st.sidebar.file_uploader("Upload a sales CSV file", type=["csv"])
st.sidebar.caption("Required columns: " + ", ".join(REQUIRED_COLUMNS))

# ---------- Load data (with error handling) ----------
try:
    if uploaded_file is not None:
        raw_df = load_csv(uploaded_file)
        source_name = uploaded_file.name
    else:
        raw_df = load_csv(SAMPLE_DATA_PATH)
        source_name = "sample_data.csv (built-in)"
except ValueError as error:
    st.error(f"Could not load the dataset: {error}")
    st.stop()

# Clean the data
clean_df, report = clean_data(raw_df)
if clean_df.empty:
    st.error("No valid rows are left after cleaning. Please check your dataset.")
    st.stop()

# ---------- Sidebar: filters (interactivity) ----------
st.sidebar.header("2. Filters")
all_years = sorted(clean_df["Year"].unique().tolist())
all_regions = sorted(clean_df["Region"].unique().tolist())
all_categories = sorted(clean_df["Category"].unique().tolist())

selected_years = st.sidebar.multiselect("Year", all_years, default=all_years)
selected_regions = st.sidebar.multiselect("Region", all_regions, default=all_regions)
selected_categories = st.sidebar.multiselect("Category", all_categories, default=all_categories)

# Keep only rows that match all selected filters
filtered_df = clean_df[
    clean_df["Year"].isin(selected_years)
    & clean_df["Region"].isin(selected_regions)
    & clean_df["Category"].isin(selected_categories)
]

if filtered_df.empty:
    st.warning("No records match the selected filters. Please change the filters.")
    st.stop()

# ---------- Section 1: Dataset ----------
st.header("1. Dataset")
with st.expander(f"View raw data from: {source_name}"):
    st.write(f"Rows: {len(raw_df)} | Columns: {raw_df.shape[1]}")
    st.dataframe(raw_df)

with st.expander("Data cleaning report"):
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Raw rows", report["raw_rows"])
    c2.metric("Duplicates removed", report["duplicates_removed"])
    c3.metric("Invalid rows removed", report["invalid_rows_removed"])
    c4.metric("Clean rows", report["clean_rows"])
    st.write("Missing values found in the raw data (per column):")
    st.dataframe(report["missing_before"].rename("Missing values").to_frame())

# ---------- Section 2: KPI cards ----------
st.header("2. Key Performance Indicators")
kpis = calculate_kpis(filtered_df)

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Revenue", format_currency(kpis["total_revenue"]))
k2.metric("Total Orders", f"{kpis['total_orders']:,}")
k3.metric("Units Sold", f"{kpis['total_units']:,}")
k4.metric("Avg Order Value", format_currency(kpis["avg_order_value"]))

if kpis["total_profit"] is not None:
    p1, p2 = st.columns(2)
    p1.metric("Total Profit", format_currency(kpis["total_profit"]))
    p2.metric("Profit Margin", f"{kpis['profit_margin']:.1f}%")
else:
    st.info("Profit figures are hidden because this dataset has no Unit_Cost data.")

# ---------- Section 3: Charts ----------
st.header("3. Interactive Charts")

monthly = monthly_sales(filtered_df)
products = product_performance(filtered_df)
categories = category_performance(filtered_df)
regions = region_performance(filtered_df)

tab_trend, tab_products, tab_category, tab_region, tab_revenue = st.tabs([
    "Monthly Trend",
    "Top Products",
    "Category Share",
    "Regional Sales",
    "Revenue Analysis",
])

with tab_trend:
    show_chart(plot_monthly_trend(monthly))

with tab_products:
    # Slider lets the user choose how many products to show
    top_n = st.slider("Number of products to show", min_value=3, max_value=10, value=10)
    show_chart(plot_top_products(products, top_n))

with tab_category:
    show_chart(plot_category_pie(categories))

with tab_region:
    show_chart(plot_region_comparison(regions))

with tab_revenue:
    show_chart(plot_revenue_analysis(categories))

# ---------- Section 4: Analysis tables ----------
st.header("4. Sales Analysis Tables")

with st.expander("Monthly sales", expanded=True):
    st.dataframe(monthly)
with st.expander("Yearly sales"):
    st.dataframe(yearly_sales(filtered_df))
with st.expander("Product performance"):
    st.dataframe(products)
with st.expander("Category performance"):
    st.dataframe(categories)
with st.expander("Regional performance"):
    st.dataframe(regions)

# ---------- Section 5: Business insights ----------
st.header("5. Business Insights")
insights = generate_insights(filtered_df)

st.subheader("Highlights")
for text in insights["highlights"]:
    st.success(text)

st.subheader("Areas to Improve")
if insights["improvements"]:
    for text in insights["improvements"]:
        st.warning(text)
else:
    st.info("No major weak areas were found in this selection.")

# ---------- Download cleaned data ----------
st.header("6. Export")
st.download_button(
    label="Download filtered clean data (CSV)",
    data=filtered_df.to_csv(index=False).encode("utf-8"),
    file_name="cleaned_sales_data.csv",
    mime="text/csv",
)
