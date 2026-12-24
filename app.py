
from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Auto Weekly KPI Report",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. PROJECT PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_superstore.csv"

PDF_PATH = BASE_DIR / "reports" / "Weekly_KPI_Report.pdf"


# =====================================================
# 3. COLOR THEME
# =====================================================

BG_COLOR = "#08182B"
CARD_COLOR = "#10243D"

CYAN = "#00D4FF"
BLUE = "#2678FF"
PURPLE = "#9165F7"
TEAL = "#00C896"
GREEN = "#00C896"
AMBER = "#FFB547"
RED = "#FF5C75"

TEXT_COLOR = "#FFFFFF"
MUTED_COLOR = "#AFC5DD"


# =====================================================
# 4. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #08182B;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #10243D;
}

[data-testid="stMetric"] {
    background-color: #10243D;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #254666;
}

[data-testid="stMetricLabel"] {
    color: #AFC5DD;
    font-size: 14px;
}

[data-testid="stMetricValue"] {
    color: #00D4FF;
    font-size: 25px;
    font-weight: bold;
}

.section-title {
    font-size: 21px;
    font-weight: bold;
    color: #00D4FF;
    padding: 12px 0px;
    margin-top: 15px;
    border-bottom: 1px solid #254666;
}

.main-title {
    font-size: 32px;
    font-weight: bold;
    color: white;
}

.subtitle {
    color: #AFC5DD;
    font-size: 14px;
}

div.stDownloadButton > button {
    background-color: #2678FF;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

div.stDownloadButton > button:hover {
    background-color: #00D4FF;
    color: #08182B;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 5. LOAD DATA
# =====================================================

@st.cache_data
def load_data():

    df = pd.read_csv(DATA_PATH)

    df.columns = df.columns.str.strip()

    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        errors="coerce"
    )

    df["Ship Date"] = pd.to_datetime(
        df["Ship Date"],
        errors="coerce"
    )

    numeric_columns = [
        "Sales",
        "Profit",
        "Quantity",
        "Discount"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    df = df.dropna(
        subset=["Order Date", "Sales", "Profit"]
    )

    return df


if not DATA_PATH.exists():

    st.error(
        f"Dataset not found: {DATA_PATH}"
    )

    st.stop()


data = load_data()


# =====================================================
# 6. SIDEBAR FILTERS
# =====================================================

st.sidebar.title("📊 Dashboard Controls")

st.sidebar.markdown("---")

st.sidebar.subheader("📅 Date Filter")

min_date = data["Order Date"].min().date()
max_date = data["Order Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:

    start_date, end_date = selected_dates

else:

    start_date = min_date
    end_date = max_date


st.sidebar.markdown("---")

st.sidebar.subheader("🌍 Region")

regions = sorted(
    data["Region"].dropna().unique().tolist()
)

selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)


st.sidebar.subheader("📦 Category")

categories = sorted(
    data["Category"].dropna().unique().tolist()
)

selected_categories = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)


st.sidebar.subheader("👥 Customer Segment")

segments = sorted(
    data["Segment"].dropna().unique().tolist()
)

selected_segments = st.sidebar.multiselect(
    "Select Segment",
    segments,
    default=segments
)


# =====================================================
# 7. APPLY FILTERS
# =====================================================

data = data[
    (data["Order Date"].dt.date >= start_date) &
    (data["Order Date"].dt.date <= end_date) &
    (data["Region"].isin(selected_regions)) &
    (data["Category"].isin(selected_categories)) &
    (data["Segment"].isin(selected_segments))
].copy()


if data.empty:

    st.warning(
        "No data available for the selected filters. "
        "Please change your filters."
    )

    st.stop()


# =====================================================
# 8. DASHBOARD HEADER
# =====================================================

st.markdown(
    '<div class="main-title">📊 AUTO WEEKLY KPI REPORT</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Interactive Business Intelligence & Weekly Performance Dashboard'
    '</div>',
    unsafe_allow_html=True
)

st.markdown("---")


# =====================================================
# 9. BUSINESS OVERVIEW
# =====================================================

st.markdown(
    '<div class="section-title">📌 BUSINESS OVERVIEW</div>',
    unsafe_allow_html=True
)

total_revenue = float(data["Sales"].sum())

total_profit = float(data["Profit"].sum())

total_orders = int(data["Order ID"].nunique())

total_customers = int(data["Customer ID"].nunique())

total_quantity = int(data["Quantity"].sum())

average_order_value = (
    total_revenue / total_orders
    if total_orders > 0 else 0
)

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue != 0 else 0
)


col1, col2, col3 = st.columns(3)

col4, col5, col6 = st.columns(3)


with col1:
    st.metric(
        "💰 Total Revenue",
        f"${total_revenue:,.2f}"
    )

with col2:
    st.metric(
        "📈 Total Profit",
        f"${total_profit:,.2f}"
    )

with col3:
    st.metric(
        "🛒 Total Orders",
        f"{total_orders:,}"
    )

with col4:
    st.metric(
        "👥 Total Customers",
        f"{total_customers:,}"
    )

with col5:
    st.metric(
        "📦 Quantity Sold",
        f"{total_quantity:,}"
    )

with col6:
    st.metric(
        "🧾 Average Order Value",
        f"${average_order_value:,.2f}"
    )


st.caption(
    f"Profit Margin: {profit_margin:.2f}%"
)

st.divider()


# =====================================================
# 10. REVENUE GAUGE CHART
# =====================================================

st.markdown(
    '<div class="section-title">🎯 REVENUE PERFORMANCE GAUGE</div>',
    unsafe_allow_html=True
)

gauge_target = st.sidebar.number_input(
    "Revenue Target ($)",
    min_value=1.0,
    value=2500000.0,
    step=50000.0
)

revenue_percentage = (
    total_revenue / gauge_target * 100
)

gauge_fig = go.Figure(
    go.Indicator(
        mode="gauge+number+delta",
        value=total_revenue,

        number={
            "prefix": "$",
            "valueformat": ",.0f",
            "font": {
                "size": 35,
                "color": CYAN
            }
        },

        delta={
            "reference": gauge_target,
            "relative": True,
            "valueformat": ".1%",
            "increasing": {
                "color": GREEN
            },
            "decreasing": {
                "color": RED
            }
        },

        title={
            "text": "Total Revenue vs Target",
            "font": {
                "size": 20,
                "color": TEXT_COLOR
            }
        },

        gauge={
            "axis": {
                "range": [0, gauge_target],
                "tickprefix": "$",
                "tickformat": ",.0f"
            },

            "bar": {
                "color": CYAN
            },

            "bgcolor": CARD_COLOR,

            "borderwidth": 2,
            "bordercolor": "#31577E",

            "steps": [
                {
                    "range": [0, gauge_target * 0.5],
                    "color": "#254666"
                },
                {
                    "range": [
                        gauge_target * 0.5,
                        gauge_target * 0.8
                    ],
                    "color": "#31577E"
                },
                {
                    "range": [
                        gauge_target * 0.8,
                        gauge_target
                    ],
                    "color": "#2678FF"
                }
            ]
        }
    )
)

gauge_fig.update_layout(
    height=350,
    paper_bgcolor=CARD_COLOR,
    font_color=TEXT_COLOR,
    margin=dict(t=70, b=25, l=40, r=40)
)

st.plotly_chart(
    gauge_fig,
    use_container_width=True
)

st.caption(
    f"Revenue Target Achievement: {revenue_percentage:.2f}%"
)

st.divider()


# =====================================================
# 11. REGIONAL SALES ANALYSIS
# =====================================================

st.markdown(
    '<div class="section-title">🌍 REGIONAL SALES PERFORMANCE</div>',
    unsafe_allow_html=True
)

region_data = (
    data.groupby("Region")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
    .sort_values("Sales", ascending=True)
)

region_fig = px.bar(
    region_data,
    x="Sales",
    y="Region",
    orientation="h",
    color="Region",
    text="Sales",
    color_discrete_sequence=[
        BLUE,
        TEAL,
        PURPLE,
        AMBER
    ],
    title="Sales by Region"
)

region_fig.update_traces(
    texttemplate="$%{text:,.0f}",
    textposition="outside",
    cliponaxis=False
)

region_fig.update_layout(
    xaxis_title="Total Sales ($)",
    yaxis_title="Region",
    showlegend=False
)

region_fig.update_xaxes(
    gridcolor="#254666"
)

region_fig.update_yaxes(
    gridcolor="#254666"
)

region_fig.update_layout(
    paper_bgcolor=CARD_COLOR,
    plot_bgcolor=CARD_COLOR,
    font_color=TEXT_COLOR,
    height=430
)

st.plotly_chart(
    region_fig,
    use_container_width=True
)

st.divider()


# =====================================================
# 12. CATEGORY SALES AND PROFIT
# =====================================================

st.markdown(
    '<div class="section-title">📊 CATEGORY SALES & PROFIT ANALYSIS</div>',
    unsafe_allow_html=True
)

category_data = (
    data.groupby("Category")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)

category_long = category_data.melt(
    id_vars="Category",
    value_vars=["Sales", "Profit"],
    var_name="Metric",
    value_name="Amount"
)

category_fig = px.bar(
    category_long,
    x="Amount",
    y="Category",
    color="Metric",
    orientation="h",
    barmode="group",
    text="Amount",
    color_discrete_map={
        "Sales": CYAN,
        "Profit": PURPLE
    },
    title="Sales vs Profit by Product Category"
)

category_fig.update_traces(
    texttemplate="$%{text:,.0f}",
    textposition="outside",
    cliponaxis=False
)

category_fig.update_layout(
    xaxis_title="Amount ($)",
    yaxis_title="Product Category",
    legend_title="Performance",
    bargap=0.35,
    paper_bgcolor=CARD_COLOR,
    plot_bgcolor=CARD_COLOR,
    font_color=TEXT_COLOR,
    height=430
)

st.plotly_chart(
    category_fig,
    use_container_width=True
)

st.divider()


# =====================================================
# 13. SUB-CATEGORY SALES ANALYSIS
# =====================================================

st.markdown(
    '<div class="section-title">🛍️ SUB-CATEGORY SALES ANALYSIS</div>',
    unsafe_allow_html=True
)

subcategory_data = (
    data.groupby("Sub-Category")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
    .sort_values("Sales", ascending=True)
)

subcategory_fig = px.bar(
    subcategory_data,
    x="Sales",
    y="Sub-Category",
    orientation="h",
    color="Profit",
    color_continuous_scale=[
        RED,
        PURPLE,
        CYAN
    ],
    text="Sales",
    hover_data=["Profit"],
    title="Sales by Sub-Category"
)

subcategory_fig.update_traces(
    texttemplate="$%{text:,.0f}",
    textposition="outside",
    cliponaxis=False
)

subcategory_fig.update_layout(
    xaxis_title="Total Sales ($)",
    yaxis_title="Sub-Category",
    paper_bgcolor=CARD_COLOR,
    plot_bgcolor=CARD_COLOR,
    font_color=TEXT_COLOR,
    height=650
)

st.plotly_chart(
    subcategory_fig,
    use_container_width=True
)

st.divider()


# =====================================================
# 14. MONTHLY SALES AND PROFIT
# =====================================================

st.markdown(
    '<div class="section-title">📅 MONTHLY BUSINESS PERFORMANCE</div>',
    unsafe_allow_html=True
)

monthly_data = data.copy()

monthly_data["Month"] = (
    monthly_data["Order Date"]
    .dt.to_period("M")
    .astype(str)
)

monthly_data = (
    monthly_data.groupby("Month")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique")
    )
    .reset_index()
)

monthly_long = monthly_data.melt(
    id_vars="Month",
    value_vars=["Sales", "Profit"],
    var_name="Metric",
    value_name="Amount"
)

monthly_fig = px.bar(
    monthly_long,
    x="Month",
    y="Amount",
    color="Metric",
    barmode="group",
    color_discrete_map={
        "Sales": CYAN,
        "Profit": PURPLE
    },
    title="Monthly Sales and Profit"
)

monthly_fig.update_layout(
    xaxis_title="Month",
    yaxis_title="Amount ($)",
    xaxis_tickangle=-45,
    paper_bgcolor=CARD_COLOR,
    plot_bgcolor=CARD_COLOR,
    font_color=TEXT_COLOR,
    height=450
)

st.plotly_chart(
    monthly_fig,
    use_container_width=True
)

st.divider()


# =====================================================
# 15. WEEKLY KPI CALCULATION
# =====================================================

st.markdown(
    '<div class="section-title">📆 WEEKLY BUSINESS PERFORMANCE</div>',
    unsafe_allow_html=True
)

weekly_data = data.copy()

weekly_data["Week"] = (
    weekly_data["Order Date"]
    .dt.to_period("W-SUN")
    .apply(lambda x: x.start_time)
)

weekly = (
    weekly_data.groupby("Week")
    .agg(
        Revenue=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique"),
        Customers=("Customer ID", "nunique"),
        Quantity=("Quantity", "sum")
    )
    .reset_index()
)

weekly["AOV"] = np.where(
    weekly["Orders"] > 0,
    weekly["Revenue"] / weekly["Orders"],
    0
)

weekly = weekly.sort_values("Week")

weekly["Revenue Growth %"] = (
    weekly["Revenue"].pct_change() * 100
)

weekly["Profit Growth %"] = (
    weekly["Profit"].pct_change() * 100
)

weekly["Orders Growth %"] = (
    weekly["Orders"].pct_change() * 100
)


# =====================================================
# 16. WEEKLY REVENUE AND PROFIT CHART
# =====================================================

weekly_long = weekly.melt(
    id_vars="Week",
    value_vars=["Revenue", "Profit"],
    var_name="Metric",
    value_name="Amount"
)

weekly_fig = px.bar(
    weekly_long,
    x="Week",
    y="Amount",
    color="Metric",
    barmode="group",
    color_discrete_map={
        "Revenue": CYAN,
        "Profit": PURPLE
    },
    title="Weekly Revenue and Profit Performance"
)

weekly_fig.update_layout(
    xaxis_title="Week",
    yaxis_title="Amount ($)",
    xaxis_tickangle=-45,
    paper_bgcolor=CARD_COLOR,
    plot_bgcolor=CARD_COLOR,
    font_color=TEXT_COLOR,
    height=450
)

st.plotly_chart(
    weekly_fig,
    use_container_width=True
)


# =====================================================
# 17. WEEKLY ORDERS CHART
# =====================================================

orders_fig = px.bar(
    weekly,
    x="Week",
    y="Orders",
    color="Orders",
    color_continuous_scale=[
        BLUE,
        CYAN,
        GREEN
    ],
    text="Orders",
    title="Weekly Order Volume"
)

orders_fig.update_traces(
    textposition="outside"
)

orders_fig.update_layout(
    xaxis_title="Week",
    yaxis_title="Total Orders",
    xaxis_tickangle=-45,
    paper_bgcolor=CARD_COLOR,
    plot_bgcolor=CARD_COLOR,
    font_color=TEXT_COLOR,
    height=400
)

st.plotly_chart(
    orders_fig,
    use_container_width=True
)

st.divider()


# =====================================================
# 18. SALES HEATMAP
# =====================================================

st.markdown(
    '<div class="section-title">🔥 SALES PERFORMANCE HEATMAP</div>',
    unsafe_allow_html=True
)

heatmap_data = data.copy()

heatmap_data["Month"] = (
    heatmap_data["Order Date"].dt.month_name()
)

heatmap_data["Weekday"] = (
    heatmap_data["Order Date"].dt.day_name()
)

month_order = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

weekday_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

heatmap_pivot = pd.pivot_table(
    heatmap_data,
    values="Sales",
    index="Month",
    columns="Weekday",
    aggfunc="sum",
    fill_value=0
)

heatmap_pivot = heatmap_pivot.reindex(
    index=month_order,
    columns=weekday_order,
    fill_value=0
)

heatmap_fig = px.imshow(
    heatmap_pivot,
    labels={
        "x": "Day of Week",
        "y": "Month",
        "color": "Sales ($)"
    },
    x=heatmap_pivot.columns,
    y=heatmap_pivot.index,
    color_continuous_scale=[
        "#10243D",
        BLUE,
        PURPLE,
        CYAN
    ],
    aspect="auto",
    title="Sales by Month and Day of Week"
)

heatmap_fig.update_layout(
    paper_bgcolor=CARD_COLOR,
    plot_bgcolor=CARD_COLOR,
    font_color=TEXT_COLOR,
    height=550
)

st.plotly_chart(
    heatmap_fig,
    use_container_width=True
)

st.divider()


# =====================================================
# 19. WEEKLY KPI REPORT TABLE
# =====================================================

st.markdown(
    '<div class="section-title">📋 WEEKLY KPI REPORT</div>',
    unsafe_allow_html=True
)

weekly_display = weekly.copy()

weekly_display["Week"] = (
    weekly_display["Week"].dt.strftime("%Y-%m-%d")
)

st.dataframe(
    weekly_display,
    use_container_width=True,
    hide_index=True
)


# =====================================================
# 20. LATEST WEEK COMPARISON
# =====================================================

st.markdown(
    '<div class="section-title">📊 LATEST WEEK COMPARISON</div>',
    unsafe_allow_html=True
)

if len(weekly) >= 2:

    latest_week = weekly.iloc[-1]

    previous_week = weekly.iloc[-2]

    c1, c2, c3 = st.columns(3)

    revenue_change = (
        latest_week["Revenue Growth %"]
    )

    profit_change = (
        latest_week["Profit Growth %"]
    )

    orders_change = (
        latest_week["Orders Growth %"]
    )

    c1.metric(
        "Latest Week Revenue",
        f"${latest_week['Revenue']:,.2f}",
        f"{revenue_change:.2f}%"
        if pd.notna(revenue_change) else None
    )

    c2.metric(
        "Latest Week Profit",
        f"${latest_week['Profit']:,.2f}",
        f"{profit_change:.2f}%"
        if pd.notna(profit_change) else None
    )

    c3.metric(
        "Latest Week Orders",
        f"{int(latest_week['Orders']):,}",
        f"{orders_change:.2f}%"
        if pd.notna(orders_change) else None
    )

else:

    st.info(
        "At least two weeks of data are required "
        "for weekly comparison."
    )


# =====================================================
# 21. DOWNLOAD REPORTS
# =====================================================

st.markdown("---")

st.markdown(
    '<div class="section-title">📥 DOWNLOAD REPORTS</div>',
    unsafe_allow_html=True
)

download_col1, download_col2 = st.columns(2)


with download_col1:

    csv_data = weekly.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download Weekly KPI CSV",
        data=csv_data,
        file_name="weekly_kpi_report.csv",
        mime="text/csv",
        use_container_width=True
    )


with download_col2:

    if PDF_PATH.exists():

        with open(PDF_PATH, "rb") as pdf_file:

            st.download_button(
                label="📄 Download PDF Report",
                data=pdf_file,
                file_name="Weekly_KPI_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

    else:

        st.info(
            "PDF report not found. Generate the PDF report first."
        )


# =====================================================
# 22. FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#AFC5DD; padding:15px;">

        <b>Auto Weekly KPI Report Dashboard</b><br>

        Built with Python | Pandas | Plotly | Streamlit

        <br><br>

        Interactive Business Intelligence Dashboard

    </div>
    """,
    unsafe_allow_html=True
)


