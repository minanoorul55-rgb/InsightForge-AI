import html
import streamlit as st
import pandas as pd
import plotly.express as px

from agents.planner import create_plan
from agents.coder import generate_code
from agents.reviewer import review_code
from agents.executor import execute_plan


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="INSIGHTFORGE AI | Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# PROFESSIONAL UI THEME
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F5F7FB;
    color: #172033;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2.5rem;
    max-width: 1580px;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263244;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #94A3B8 !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 8px 10px;
    border-radius: 8px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #263449;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background: #1E293B !important;
    border: 1px dashed #64748B !important;
    border-radius: 13px !important;
    padding: 10px !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
    background: #F8FAFC !important;
    border: 1px dashed #94A3B8 !important;
    border-radius: 9px !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] p,
[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] span {
    color: #334155 !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] button {
    background: #2563EB !important;
    color: #FFFFFF !important;
    border: 0 !important;
    border-radius: 7px !important;
    font-weight: 600 !important;
}

.main-title {
    color: #111827;
    font-size: 30px;
    font-weight: 800;
    letter-spacing: -0.7px;
}

.subtitle {
    color: #64748B;
    font-size: 14px;
    margin-top: 3px;
}

.section-heading {
    color: #172033;
    font-size: 19px;
    font-weight: 700;
    margin: 22px 0 12px 0;
    letter-spacing: -0.25px;
}

.metric-card {
    position: relative;
    overflow: hidden;
    background: linear-gradient(145deg, #FFFFFF 0%, #FBFDFF 100%);
    border: 1px solid #E5EAF2;
    border-radius: 14px;
    padding: 20px 21px;
    min-height: 132px;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.035);
    transition:
        transform 220ms ease,
        box-shadow 220ms ease,
        border-color 220ms ease,
        background 220ms ease;
    cursor: pointer;
}

.metric-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 4px;
    background: linear-gradient(
        90deg,
        #2563EB 0%,
        #06B6D4 35%,
        #8B5CF6 70%,
        #EC4899 100%
    );
    opacity: 0;
    transition: opacity 220ms ease;
}

.metric-card:hover {
    transform: translateY(-6px);
    background: linear-gradient(
        135deg,
        #EFF6FF 0%,
        #F5F3FF 52%,
        #FDF2F8 100%
    );
    border-color: #93C5FD;
    box-shadow:
        0 14px 30px rgba(37, 99, 235, 0.13),
        0 5px 12px rgba(139, 92, 246, 0.09);
}

.metric-card:hover::before {
    opacity: 1;
}

.metric-card:hover .metric-label {
    color: #1D4ED8;
}

.metric-card:hover .metric-value {
    color: #1E3A8A;
}

.metric-card:hover .metric-icon {
    transform: scale(1.18) rotate(-6deg);
    filter: saturate(1.35);
}

.metric-icon {
    transition: transform 220ms ease, filter 220ms ease;
}

.metric-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.metric-label {
    color: #64748B;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.65px;
    text-transform: uppercase;
}

.metric-icon {
    font-size: 19px;
}

.metric-value {
    color: #111827;
    font-size: 27px;
    font-weight: 800;
    margin-top: 13px;
    line-height: 1.15;
}

.metric-note {
    color: #94A3B8;
    font-size: 11px;
    margin-top: 7px;
}

.panel {
    background: #FFFFFF;
    border: 1px solid #E5EAF2;
    border-radius: 14px;
    padding: 17px;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.025);
}

.insight-card {
    background: #EFF6FF;
    border: 1px solid #DBEAFE;
    border-radius: 12px;
    padding: 14px 16px;
    min-height: 90px;
}

.insight-title {
    color: #1D4ED8;
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.insight-value {
    color: #172554;
    font-size: 17px;
    font-weight: 700;
    margin-top: 7px;
}

.insight-detail {
    color: #475569;
    font-size: 12px;
    margin-top: 4px;
}

.status-card {
    background: #064E3B;
    border: 1px solid #059669;
    border-radius: 12px;
    padding: 13px;
    margin-top: 14px;
}

.status-title {
    color: #6EE7B7;
    font-weight: 700;
    font-size: 13px;
}

.status-detail {
    color: #D1FAE5;
    font-size: 11px;
    margin-top: 5px;
}

.stButton > button, .stDownloadButton > button {
    border-radius: 8px;
    font-weight: 600;
}

.stApp input, .stApp textarea {
    background: #FFFFFF !important;
    color: #111827 !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 10px;
}

[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
}

[data-testid="stExpander"] summary {
    color: #172033 !important;
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}

hr {
    border-color: #E5EAF2;
}

.stButton > button:focus,
.stDownloadButton > button:focus {
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.18);
}

@media (max-width: 800px) {
    .main-title { font-size: 25px; }
    .metric-value { font-size: 22px; }
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# SESSION STATE
# =========================================================

if "df" not in st.session_state:
    st.session_state.df = None

if "upload_name" not in st.session_state:
    st.session_state.upload_name = None

if "analysis_history" not in st.session_state:
    st.session_state.analysis_history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def page_heading(title, subtitle=""):
    st.markdown(f'<div class="main-title">{html.escape(title)}</div>',
                unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="subtitle">{html.escape(subtitle)}</div>',
                    unsafe_allow_html=True)


def metric_card(label, value, icon, note=""):
    safe_label = html.escape(str(label))
    safe_value = html.escape(str(value))
    safe_note = html.escape(str(note))
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-top">
            <div class="metric-label">{safe_label}</div>
            <div class="metric-icon">{icon}</div>
        </div>
        <div class="metric-value">{safe_value}</div>
        <div class="metric-note">{safe_note}</div>
    </div>
    """, unsafe_allow_html=True)


def insight_card(title, value, detail):
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-title">{html.escape(str(title))}</div>
        <div class="insight-value">{html.escape(str(value))}</div>
        <div class="insight-detail">{html.escape(str(detail))}</div>
    </div>
    """, unsafe_allow_html=True)


def find_column(columns, candidates):
    """Find a column using case-insensitive exact matching."""
    lookup = {str(col).strip().lower(): col for col in columns}
    for candidate in candidates:
        if candidate.lower() in lookup:
            return lookup[candidate.lower()]
    return None


def format_number(value):
    try:
        return f"{float(value):,.2f}"
    except (TypeError, ValueError):
        return str(value)


def make_empty_state():
    st.markdown("""
    <div style="
        background:#FFFFFF;
        border:1px solid #E2E8F0;
        border-radius:16px;
        padding:55px 24px;
        text-align:center;
        margin-top:22px;
    ">
        <div style="font-size:46px;">📊</div>
        <h2 style="color:#111827;margin:12px 0 8px;">Welcome to InsightForge AI</h2>
        <p style="color:#64748B;margin:0;">
            Turn your raw data into clear, actionable business insights.
        </p>
        <p style="color:#2563EB;font-weight:600;margin-top:16px;">
            Upload a CSV dataset from the sidebar to get started.
        </p>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown("# 📊 INSIGHTFORGE AI")
    st.caption("INTELLIGENT DATA ANALYTICS")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Dataset Explorer",
            "Visual Analytics",
            "AI Data Assistant",
            "Agent Monitor"
        ],
        key="navigation_page"
    )

    st.divider()
    st.markdown("### 📁 DATA SOURCE")
    st.caption("Upload your dataset")

    uploaded_file = st.file_uploader(
        "Choose CSV file",
        type=["csv"],
        help="Upload a CSV file to start analysing your data.",
        label_visibility="collapsed",
        key="dataset_uploader"
    )

    if uploaded_file is not None:
        try:
            uploaded_df = pd.read_csv(uploaded_file)
            st.session_state.df = uploaded_df
            st.session_state.upload_name = uploaded_file.name
        except Exception as exc:
            st.error(f"Could not read this CSV file: {exc}")

    if st.session_state.df is not None:
        safe_filename = html.escape(
            st.session_state.upload_name or "CSV Dataset"
        )
        st.markdown(f"""
        <div class="status-card">
            <div class="status-title">● Dataset Connected</div>
            <div class="status-detail">{safe_filename}</div>
            <div class="status-detail">Ready for analysis</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    st.caption("INSIGHTFORGE AI | Multi-Agent Analytics")


# =========================================================
# DATA PREPARATION
# =========================================================

df = st.session_state.df

# Identify common business metric columns first, then safely coerce their
# contents to numeric. Invalid text (for example, "abc" in Sales) becomes NaN
# and is handled as a missing value instead of breaking calculations.
if df is not None:
    sales_column = find_column(
        df.columns, ["sales", "revenue", "total sales"]
    )
    profit_column = find_column(
        df.columns, ["profit", "net profit", "total profit"]
    )
    quantity_column = find_column(
        df.columns, ["quantity", "qty", "units"]
    )

    for metric_column in [sales_column, profit_column, quantity_column]:
        if metric_column is not None:
            df[metric_column] = pd.to_numeric(
                df[metric_column], errors="coerce"
            )

    # Keep the normalized DataFrame in session state so every module
    # (Dashboard, Explorer, Visual Analytics and AI Assistant) sees the
    # same numeric values and missing-value representation.
    st.session_state.df = df

    numeric_columns = df.select_dtypes(include="number").columns.tolist()
    categorical_columns = df.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()
else:
    sales_column = None
    profit_column = None
    quantity_column = None
    numeric_columns = []
    categorical_columns = []

category_column = find_column(
    categorical_columns,
    ["region", "category", "segment", "state", "city", "country"]
) if df is not None else None


# =========================================================
# DASHBOARD
# =========================================================

if page == "Dashboard":
    page_heading("Analytics Overview", "Your intelligent data workspace")

    if df is not None:
        source_label = html.escape(st.session_state.upload_name or "Uploaded dataset")
        st.markdown(
            f"""
            <div style="
                display:flex; align-items:center; gap:8px;
                margin-top:14px; margin-bottom:4px;
                color:#64748B; font-size:12px;
            ">
                <span style="
                    display:inline-block; width:8px; height:8px;
                    border-radius:50%; background:#10B981;
                "></span>
                <span>LIVE DATASET</span>
                <span style="color:#CBD5E1;">|</span>
                <strong style="color:#334155;">{source_label}</strong>
            </div>
            """,
            unsafe_allow_html=True
        )

    if df is None:
        make_empty_state()

    else:
        total_rows = len(df)
        total_columns = len(df.columns)
        total_sales = df[sales_column].sum() if sales_column else None
        total_profit = df[profit_column].sum() if profit_column else None
        total_quantity = df[quantity_column].sum() if quantity_column else None

        profit_margin = None
        if sales_column and profit_column and total_sales:
            profit_margin = (total_profit / total_sales) * 100

        st.write("")
        st.markdown('<div class="section-heading">Business Snapshot</div>',
                    unsafe_allow_html=True)

        kpi_columns = st.columns(4)

        with kpi_columns[0]:
            metric_card("Total Records", f"{total_rows:,}", "🗂️",
                        "Rows in uploaded dataset")

        with kpi_columns[1]:
            metric_card("Total Columns", f"{total_columns:,}", "📋",
                        "Available data fields")

        with kpi_columns[2]:
            metric_card(
                "Total Sales" if sales_column else "Numeric Fields",
                format_number(total_sales) if sales_column else f"{len(numeric_columns)}",
                "💰" if sales_column else "🔢",
                sales_column if sales_column else "Detected numeric columns"
            )

        with kpi_columns[3]:
            metric_card(
                "Total Profit" if profit_column else "Data Quality",
                format_number(total_profit) if profit_column else f"{df.isna().sum().sum():,} missing",
                "📈" if profit_column else "🧹",
                profit_column if profit_column else "Missing cells in dataset"
            )

        # Keep the primary KPI row balanced; margin and quantity are shown
        # in the business-insights section rather than creating a partial row.

        st.write("")
        st.markdown('<div class="section-heading">Performance Analytics</div>',
                    unsafe_allow_html=True)

        # Two charts based on available dataset columns
        chart_left, chart_right = st.columns(2)

        with chart_left:
            if sales_column and category_column:
                sales_chart_data = (
                    df.groupby(category_column, dropna=False)[sales_column]
                    .sum()
                    .reset_index()
                    .sort_values(sales_column, ascending=False)
                )
                sales_fig = px.bar(
                    sales_chart_data,
                    x=category_column,
                    y=sales_column,
                    color=category_column,
                    color_discrete_sequence=[
                        "#234E83", "#3478A8", "#5B9BC2",
                        "#8ABBD4", "#B7D5E5", "#426A91"
                    ],
                    title=f"Sales by {category_column}",
                    template="plotly_white"
                )
                sales_fig.update_traces(
                    marker_line_width=0,
                    hovertemplate="%{x}<br>Sales: %{y:,.2f}<extra></extra>"
                )
                sales_fig.update_layout(
                    height=390,
                    margin=dict(l=18, r=18, t=58, b=22),
                    showlegend=False,
                    title_font_size=16,
                    title_font_color="#172033",
                    font_family="Inter",
                    paper_bgcolor="#FFFFFF",
                    plot_bgcolor="#FFFFFF",
                    xaxis_title=category_column,
                    yaxis_title=sales_column,
                    xaxis=dict(showgrid=False, linecolor="#E5EAF2"),
                    yaxis=dict(gridcolor="#EEF2F7", zeroline=False),
                    bargap=0.38
                )
                st.plotly_chart(sales_fig, use_container_width=True)
            elif numeric_columns:
                metric = sales_column or numeric_columns[0]
                st.info(f"Add a categorical column to view {metric} by category.")
            else:
                st.info("No numeric columns are available for sales analysis.")

        with chart_right:
            if profit_column and category_column:
                profit_chart_data = (
                    df.groupby(category_column, dropna=False)[profit_column]
                    .sum()
                    .reset_index()
                    .sort_values(profit_column, ascending=False)
                )
                profit_fig = px.pie(
                    profit_chart_data,
                    names=category_column,
                    values=profit_column,
                    hole=0.55,
                    title=f"Profit Distribution by {category_column}",
                    template="plotly_white"
                )
                profit_fig.update_traces(
                    textposition="inside",
                    textinfo="percent",
                    hole=0.62,
                    marker_line_color="#FFFFFF",
                    marker_line_width=2,
                    hovertemplate="%{label}<br>Profit: %{value:,.2f}<br>Share: %{percent}<extra></extra>"
                )
                profit_fig.update_layout(
                    height=390,
                    margin=dict(l=18, r=18, t=58, b=22),
                    title_font_size=16,
                    title_font_color="#172033",
                    font_family="Inter",
                    legend_title_text=category_column,
                    paper_bgcolor="#FFFFFF",
                    plot_bgcolor="#FFFFFF"
                )
                st.plotly_chart(profit_fig, use_container_width=True)
            elif len(numeric_columns) >= 2:
                st.info("A column named Profit was not detected. Use Visual Analytics to compare metrics.")
            else:
                st.info("Profit distribution requires a numeric Profit column and a category column.")

        # Rule-based insights from the uploaded data
        st.markdown('<div class="section-heading">Quick Business Insights</div>',
                    unsafe_allow_html=True)
        insight_cols = st.columns(3)

        with insight_cols[0]:
            if not df.empty and sales_column and category_column:
                sales_by_group = df.groupby(category_column, dropna=False)[sales_column].sum()
                if not sales_by_group.empty:
                    best_sales = sales_by_group.idxmax()
                    best_sales_value = sales_by_group.max()
                    insight_card("Top Sales Performer", str(best_sales),
                                 f"Sales: {format_number(best_sales_value)}")
                else:
                    insight_card("Top Sales Performer", "Not available",
                                 "No records are available to analyse")
            else:
                insight_card("Top Sales Performer", "Not available",
                             "No records available" if df.empty else
                             "Requires Sales and a categorical field")

        with insight_cols[1]:
            if not df.empty and profit_column and category_column:
                profit_by_group = df.groupby(category_column, dropna=False)[profit_column].sum()
                if not profit_by_group.empty:
                    best_profit = profit_by_group.idxmax()
                    insight_card("Highest Profit", str(best_profit),
                                 f"Profit: {format_number(profit_by_group.max())}")
                else:
                    insight_card("Highest Profit", "Not available",
                                 "No records are available to analyse")
            else:
                insight_card("Highest Profit", "Not available",
                             "No records available" if df.empty else
                             "Requires Profit and a categorical field")

        with insight_cols[2]:
            if profit_margin is not None:
                insight_card("Overall Profit Margin", f"{profit_margin:.2f}%",
                             "Profit as a share of total sales")
            elif total_quantity is not None:
                insight_card("Total Quantity", format_number(total_quantity),
                             f"Total units from {quantity_column}")
            else:
                insight_card("Dataset Coverage", f"{total_rows:,} records",
                             f"Across {total_columns} available fields")

        # Dataset quality summary
        st.markdown('<div class="section-heading">Dataset Health</div>',
                    unsafe_allow_html=True)
        missing_cells = int(df.isna().sum().sum())
        duplicate_rows = int(df.duplicated().sum())
        quality_cols = st.columns(3)

        with quality_cols[0]:
            metric_card("Missing Cells", f"{missing_cells:,}", "🧩",
                        "Empty values across all columns")
        with quality_cols[1]:
            metric_card("Duplicate Rows", f"{duplicate_rows:,}", "📑",
                        "Repeated complete records")
        with quality_cols[2]:
            metric_card("Numeric / Categorical",
                        f"{len(numeric_columns)} / {len(categorical_columns)}",
                        "🔎", "Detected column types")

        st.markdown('<div class="section-heading">Dataset Preview</div>',
                    unsafe_allow_html=True)
        st.dataframe(df.head(10), use_container_width=True, hide_index=True)

        with st.expander("View detected dataset columns"):
            info1, info2 = st.columns(2)
            with info1:
                st.markdown("**Numeric Columns**")
                st.write(numeric_columns if numeric_columns else "None detected")
            with info2:
                st.markdown("**Categorical Columns**")
                st.write(categorical_columns if categorical_columns else "None detected")


# =========================================================
# DATASET EXPLORER
# =========================================================

elif page == "Dataset Explorer":
    page_heading(
        "Dataset Explorer",
        "Inspect, understand, clean and filter your uploaded data"
    )

    if df is None:
        st.info("Upload a CSV dataset from the sidebar to explore your data.")
    else:
        total_cells = int(df.shape[0] * df.shape[1])
        missing_cells = int(df.isna().sum().sum())
        completeness = (
            ((total_cells - missing_cells) / total_cells) * 100
            if total_cells else 100.0
        )
        duplicate_rows = int(df.duplicated().sum())

        # Dataset summary cards
        st.markdown('<div class="section-heading">Dataset Overview</div>',
                    unsafe_allow_html=True)
        overview_cols = st.columns(4)
        overview_items = [
            ("TOTAL RECORDS", f"{len(df):,}", "🗂️", "Rows in uploaded dataset"),
            ("TOTAL COLUMNS", f"{len(df.columns):,}", "📋", "Available data fields"),
            ("DATA COMPLETENESS", f"{completeness:.1f}%", "✅", "Non-empty cell percentage"),
            ("DUPLICATE ROWS", f"{duplicate_rows:,}", "🔁", "Repeated complete records"),
        ]
        for col, item in zip(overview_cols, overview_items):
            with col:
                metric_card(*item)

        # Dataset preview and search
        st.markdown('<div class="section-heading">Dataset Preview</div>',
                    unsafe_allow_html=True)
        search_col, rows_col = st.columns([3, 1])
        with search_col:
            search_text = st.text_input(
                "Search records",
                placeholder="Search across all columns...",
                key="explorer_search"
            )
        with rows_col:
            preview_limit = st.selectbox(
                "Rows to display",
                [10, 25, 50, 100, "All"],
                index=0,
                key="explorer_preview_limit"
            )

        explorer_df = df.copy()
        if search_text.strip():
            search_mask = explorer_df.astype(str).apply(
                lambda column: column.str.contains(
                    search_text.strip(), case=False, na=False, regex=False
                )
            ).any(axis=1)
            explorer_df = explorer_df.loc[search_mask]

        st.caption(
            f"Showing {len(explorer_df):,} matching record(s) "
            f"out of {len(df):,} total records."
        )
        display_df = (
            explorer_df if preview_limit == "All"
            else explorer_df.head(int(preview_limit))
        )
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        # Filtering controls
        filter_heading_col, clear_col = st.columns([5, 1])
        with filter_heading_col:
            st.markdown(
                '<div class="section-heading">Advanced Data Filters</div>',
                unsafe_allow_html=True
            )
        with clear_col:
            if st.button("↺ Clear All", key="explorer_clear_filters"):
                for state_key, default_value in {
                    "explorer_category_column": "None",
                    "explorer_category_values": [],
                    "explorer_numeric_column": "None",
                    "explorer_sort_column": "None",
                    "explorer_sort_order": "Ascending",
                    "explorer_page_size": 10,
                    "explorer_page_number": 1,
                }.items():
                    st.session_state[state_key] = default_value

                for state_key in list(st.session_state.keys()):
                    if state_key.startswith("range_"):
                        del st.session_state[state_key]

                st.rerun()

        filter_left, filter_right = st.columns(2)

        filtered_df = explorer_df.copy()

        with filter_left:
            if categorical_columns:
                filter_column = st.selectbox(
                    "Filter by category",
                    ["None"] + categorical_columns,
                    key="explorer_category_column"
                )
                if filter_column != "None":
                    category_values = sorted(
                        filtered_df[filter_column].dropna().unique().tolist(),
                        key=lambda value: str(value)
                    )
                    selected_values = st.multiselect(
                        "Choose one or more values",
                        category_values,
                        key="explorer_category_values"
                    )
                    if selected_values:
                        filtered_df = filtered_df[
                            filtered_df[filter_column].isin(selected_values)
                        ]
            else:
                st.info("No categorical columns were detected.")

        with filter_right:
            if numeric_columns:
                numeric_filter_column = st.selectbox(
                    "Filter by numeric range",
                    ["None"] + numeric_columns,
                    key="explorer_numeric_column"
                )
                if numeric_filter_column != "None":
                    numeric_series = pd.to_numeric(
                        filtered_df[numeric_filter_column], errors="coerce"
                    ).dropna()
                    if not numeric_series.empty:
                        lower_bound = float(numeric_series.min())
                        upper_bound = float(numeric_series.max())
                        if lower_bound < upper_bound:
                            selected_range = st.slider(
                                "Select value range",
                                min_value=lower_bound,
                                max_value=upper_bound,
                                value=(lower_bound, upper_bound),
                                key=f"range_{numeric_filter_column}"
                            )
                            filtered_df = filtered_df[
                                pd.to_numeric(
                                    filtered_df[numeric_filter_column],
                                    errors="coerce"
                                ).between(*selected_range)
                            ]
                        else:
                            st.caption(
                                f"All valid values are {lower_bound:,.2f}."
                            )
                    else:
                        st.info("No valid numeric values available to filter.")
            else:
                st.info("No numeric columns were detected.")

        st.markdown(
            f'<div class="insight-card"><div class="insight-title">FILTER RESULT</div>'
            f'<div class="insight-value">{len(filtered_df):,} records</div>'
            f'<div class="insight-detail">Records matching the selected filters</div></div>',
            unsafe_allow_html=True
        )

        # Sorting and pagination for filtered results
        st.markdown("**Sort and browse results**")
        sort_col, order_col, page_size_col = st.columns([2, 1, 1])

        with sort_col:
            sort_column = st.selectbox(
                "Sort by column",
                ["None"] + df.columns.tolist(),
                key="explorer_sort_column"
            )
        with order_col:
            sort_ascending = st.selectbox(
                "Sort order",
                ["Ascending", "Descending"],
                key="explorer_sort_order"
            ) == "Ascending"
        with page_size_col:
            page_size = st.selectbox(
                "Rows per page",
                [10, 25, 50, 100],
                key="explorer_page_size"
            )

        if sort_column != "None":
            filtered_df = filtered_df.sort_values(
                by=sort_column,
                ascending=sort_ascending,
                na_position="last"
            )

        total_filtered = len(filtered_df)
        total_pages = max(1, (total_filtered + page_size - 1) // page_size)

        page_col, page_info_col = st.columns([1, 4])
        with page_col:
            page_number = st.number_input(
                "Page",
                min_value=1,
                max_value=total_pages,
                value=min(
                    int(st.session_state.get("explorer_page_number", 1)),
                    total_pages
                ),
                step=1,
                key="explorer_page_number"
            )
        with page_info_col:
            st.caption(
                f"Page {page_number} of {total_pages} · "
                f"{total_filtered:,} matching records"
            )

        start_index = (int(page_number) - 1) * page_size
        end_index = start_index + page_size
        page_df = filtered_df.iloc[start_index:end_index]

        st.dataframe(
            page_df,
            use_container_width=True,
            hide_index=True
        )

        download_col, info_col = st.columns([1, 5])
        with download_col:
            st.download_button(
                "⬇️ Download CSV",
                filtered_df.to_csv(index=False).encode("utf-8"),
                "filtered_dataset.csv",
                "text/csv",
                key="download_explorer_csv"
            )
        with info_col:
            st.caption(
                "Download includes all matching filtered records, "
                "not only the rows on the current page."
            )

        # Data quality and descriptive statistics
        st.markdown('<div class="section-heading">Data Quality</div>',
                    unsafe_allow_html=True)
        quality_cols = st.columns(3)
        with quality_cols[0]:
            metric_card(
                "MISSING CELLS",
                f"{missing_cells:,}",
                "🧩",
                "Empty values across all columns"
            )
        with quality_cols[1]:
            metric_card(
                "DUPLICATE ROWS",
                f"{duplicate_rows:,}",
                "📑",
                "Repeated complete records"
            )
        with quality_cols[2]:
            metric_card(
                "NUMERIC / CATEGORICAL",
                f"{len(numeric_columns)} / {len(categorical_columns)}",
                "🔎",
                "Detected column types"
            )

        st.markdown('<div class="section-heading">Dataset Statistics</div>',
                    unsafe_allow_html=True)
        stats_tab, columns_tab = st.tabs(
            ["Statistical Summary", "Column Details"]
        )
        with stats_tab:
            st.dataframe(
                df.describe(include="all").T,
                use_container_width=True
            )
        with columns_tab:
            column_details = pd.DataFrame({
                "Column": df.columns.astype(str),
                "Data Type": [str(dtype) for dtype in df.dtypes],
                "Non-Null Values": [int(df[column].notna().sum()) for column in df.columns],
                "Missing Values": [int(df[column].isna().sum()) for column in df.columns],
                "Unique Values": [int(df[column].nunique(dropna=True)) for column in df.columns],
            })
            st.dataframe(
                column_details,
                use_container_width=True,
                hide_index=True
            )


# =========================================================
# VISUAL ANALYTICS
# =========================================================

elif page == "Visual Analytics":
    page_heading(
        "Visual Analytics",
        "Build interactive, presentation-ready charts from your dataset"
    )

    if df is None:
        st.info("Upload a CSV dataset from the sidebar to start visualising your data.")
    elif not numeric_columns:
        st.warning("No numeric columns were detected. Upload a dataset with at least one numeric field.")
    else:
        st.markdown(
            '<div class="section-heading">Chart configuration</div>',
            unsafe_allow_html=True
        )

        chart_options = [
            "Bar Chart", "Line Chart", "Area Chart",
            "Pie Chart", "Histogram", "Box Plot", "Scatter Plot"
        ]

        row1 = st.columns([1.2, 1.2, 1.2])
        with row1[0]:
            metric = st.selectbox(
                "Primary metric",
                numeric_columns,
                key="visual_metric"
            )
        with row1[1]:
            chart_type = st.selectbox(
                "Visualisation type",
                chart_options,
                key="visual_chart_type"
            )
        with row1[2]:
            aggregation = st.selectbox(
                "Aggregation",
                ["Sum", "Average", "Count", "Minimum", "Maximum"],
                key="visual_aggregation",
                disabled=chart_type in ["Histogram", "Box Plot", "Scatter Plot"]
            )

        category = None
        if chart_type not in ["Histogram", "Box Plot", "Scatter Plot"] and categorical_columns:
            row2 = st.columns([1.5, 1, 1])
            with row2[0]:
                category = st.selectbox(
                    "Group data by",
                    categorical_columns,
                    key="visual_category"
                )
            with row2[1]:
                sort_order = st.selectbox(
                    "Sort results",
                    ["Highest first", "Lowest first", "Category name"],
                    key="visual_sort"
                )
            with row2[2]:
                top_n = st.selectbox(
                    "Show categories",
                    ["All", 5, 10, 15, 20],
                    key="visual_top_n"
                )
        elif chart_type == "Scatter Plot":
            scatter_options = [column for column in numeric_columns if column != metric]
            if scatter_options:
                scatter_controls = st.columns([1.5, 1])
                with scatter_controls[0]:
                    x_metric = st.selectbox(
                        "X-axis metric",
                        scatter_options,
                        key="visual_scatter_x"
                    )
                with scatter_controls[1]:
                    scatter_colour = st.selectbox(
                        "Colour points by (optional)",
                        ["None"] + categorical_columns,
                        key="visual_scatter_colour"
                    )
                category = None if scatter_colour == "None" else scatter_colour
            else:
                x_metric = None
                st.info("Scatter Plot requires at least two numeric columns.")
        elif chart_type == "Box Plot" and categorical_columns:
            category = st.selectbox(
                "Group boxes by (optional)",
                ["None"] + categorical_columns,
                key="visual_box_category"
            )
            if category == "None":
                category = None

        # Optional two-metric comparison mode
        comparison_mode = False
        comparison_metric = None
        if categorical_columns and len(numeric_columns) > 1 and chart_type in [
            "Bar Chart", "Line Chart", "Area Chart"
        ]:
            comparison_mode = st.toggle(
                "Enable metric comparison",
                value=False,
                key="visual_comparison_mode",
                help="Compare two numeric metrics across the selected categories."
            )
            if comparison_mode:
                comparison_options = [
                    column for column in numeric_columns if column != metric
                ]
                comparison_metric = st.selectbox(
                    "Compare with",
                    comparison_options,
                    key="visual_comparison_metric"
                )

        # Summary metrics
        numeric_series = pd.to_numeric(df[metric], errors="coerce").dropna()
        if not numeric_series.empty:
            summary_cols = st.columns(4)
            summary_values = [
                ("TOTAL", f"{numeric_series.sum():,.2f}", "Σ", f"Total {metric.lower()}"),
                ("AVERAGE", f"{numeric_series.mean():,.2f}", "∅", f"Mean {metric.lower()}"),
                ("HIGHEST", f"{numeric_series.max():,.2f}", "↑", f"Maximum {metric.lower()}"),
                ("LOWEST", f"{numeric_series.min():,.2f}", "↓", f"Minimum {metric.lower()}"),
            ]
            for col, item in zip(summary_cols, summary_values):
                with col:
                    metric_card(*item)

        st.markdown(
            '<div class="section-heading">Visualisation</div>',
            unsafe_allow_html=True
        )

        fig = None
        chart_data = None
        comparison_data = None

        if chart_type == "Histogram":
            fig = px.histogram(
                df, x=metric, nbins=30,
                title=f"Distribution of {metric}",
                labels={metric: metric},
                template="plotly_white",
                color_discrete_sequence=["#2563EB"]
            )
            fig.update_traces(marker_line_color="white", marker_line_width=1)

        elif chart_type == "Box Plot":
            box_args = {"x": category, "y": metric} if category else {"y": metric}
            fig = px.box(
                df, **box_args,
                title=f"{metric} distribution" + (f" by {category}" if category else ""),
                template="plotly_white",
                color=category if category else None,
                color_discrete_sequence=["#2563EB", "#0D9488", "#8B5CF6", "#F59E0B"]
            )

        elif chart_type == "Scatter Plot":
            if x_metric:
                fig = px.scatter(
                    df, x=x_metric, y=metric,
                    title=f"{metric} vs {x_metric}",
                    template="plotly_white",
                    color=category if category else None,
                    hover_data=df.columns.tolist(),
                    color_discrete_sequence=["#2563EB", "#0D9488", "#8B5CF6", "#F59E0B"],
                    opacity=0.82
                )
                fig.update_traces(
                    marker=dict(size=10, line=dict(width=1, color="#FFFFFF")),
                    selector=dict(mode="markers")
                )

        elif category is None:
            st.info("Select a categorical column to group the data for this chart.")
        else:
            grouped = df.groupby(category, dropna=False)[metric]

            def aggregate_column(column_name):
                series = df.groupby(category, dropna=False)[column_name]
                if aggregation == "Sum":
                    result = series.sum()
                elif aggregation == "Average":
                    result = series.mean()
                elif aggregation == "Count":
                    result = series.count()
                elif aggregation == "Minimum":
                    result = series.min()
                else:
                    result = series.max()
                return result.rename(column_name).reset_index()

            chart_data = aggregate_column(metric)

            if comparison_mode and comparison_metric:
                comparison_data = aggregate_column(comparison_metric)
                chart_data = chart_data.merge(
                    comparison_data,
                    on=category,
                    how="outer"
                )

            if sort_order == "Highest first":
                chart_data = chart_data.sort_values(metric, ascending=False)
            elif sort_order == "Lowest first":
                chart_data = chart_data.sort_values(metric, ascending=True)
            else:
                chart_data = chart_data.sort_values(category, key=lambda col: col.astype(str))

            if top_n != "All":
                chart_data = chart_data.head(int(top_n))

            if comparison_mode and comparison_metric:
                comparison_long = chart_data.melt(
                    id_vars=[category],
                    value_vars=[metric, comparison_metric],
                    var_name="Metric",
                    value_name="Value"
                )
                if chart_type == "Line Chart":
                    fig = px.line(
                        comparison_long,
                        x=category,
                        y="Value",
                        color="Metric",
                        markers=True,
                        title=f"{metric} vs {comparison_metric} by {category}",
                        template="plotly_white",
                        color_discrete_sequence=["#2563EB", "#0D9488"]
                    )
                elif chart_type == "Area Chart":
                    fig = px.area(
                        comparison_long,
                        x=category,
                        y="Value",
                        color="Metric",
                        title=f"{metric} vs {comparison_metric} by {category}",
                        template="plotly_white",
                        color_discrete_sequence=["#2563EB", "#0D9488"]
                    )
                else:
                    fig = px.bar(
                        comparison_long,
                        x=category,
                        y="Value",
                        color="Metric",
                        barmode="group",
                        title=f"{metric} vs {comparison_metric} by {category}",
                        template="plotly_white",
                        text_auto=".2s",
                        color_discrete_sequence=["#2563EB", "#0D9488"]
                    )
            elif chart_type == "Bar Chart":
                fig = px.bar(
                    chart_data,
                    x=category,
                    y=metric,
                    title=f"{aggregation} {metric} by {category}",
                    template="plotly_white",
                    color=category,
                    color_discrete_sequence=[
                        "#2563EB",
                        "#0D9488",
                        "#8B5CF6",
                        "#F59E0B",
                        "#EC4899",
                        "#64748B"
                    ],
                    text_auto=".2s"
                )

                fig.update_traces(
                    textposition="outside",
                    marker_line_width=0,
                    hovertemplate=(
                        "<b>%{x}</b><br>"
                        "Value: %{y:,.2f}"
                        "<extra></extra>"
                    )
                )

                fig.update_layout(showlegend=False)
            elif not comparison_mode and chart_type == "Line Chart":
                fig = px.line(
                    chart_data, x=category, y=metric,
                    title=f"{aggregation} {metric} by {category}",
                    template="plotly_white",
                    markers=True,
                    color_discrete_sequence=["#2563EB"]
                )
            elif not comparison_mode and chart_type == "Area Chart":
                fig = px.area(
                    chart_data, x=category, y=metric,
                    title=f"{aggregation} {metric} by {category}",
                    template="plotly_white",
                    color_discrete_sequence=["#2563EB"]
                )
            elif not comparison_mode and chart_type == "Pie Chart":
                fig = px.pie(
                    chart_data, names=category, values=metric,
                    title=f"{aggregation} {metric} share by {category}",
                    template="plotly_white",
                    hole=0.48,
                    color_discrete_sequence=[
                        "#2563EB", "#0D9488", "#8B5CF6",
                        "#F59E0B", "#EF4444", "#64748B"
                    ]
                )
                fig.update_traces(
                    textposition="inside",
                    textinfo="percent+label",
                    marker=dict(line=dict(color="white", width=2))
                )

        if fig is not None:
            fig.update_layout(
                height=500,
                font=dict(
                    family="Inter, sans-serif",
                    size=12,
                    color="#1E293B"
                ),
                title=dict(
                    font=dict(size=19, color="#0F172A"),
                    x=0.02,
                    xanchor="left"
                ),
                paper_bgcolor="white",
                plot_bgcolor="white",
                margin=dict(l=25, r=25, t=70, b=35),

                # Professional hover tooltip
                hoverlabel=dict(
                    bgcolor="#0F172A",
                    font=dict(
                        color="#FFFFFF",
                        size=13,
                        family="Inter"
                    ),
                    bordercolor="#334155",
                    namelength=-1
                ),

                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=1.02,
                    xanchor="right",
                    x=1
                ),

                hovermode="closest",
                transition=dict(duration=250)
            )
            fig.update_xaxes(showgrid=False, linecolor="#E2E8F0")
            fig.update_yaxes(
                showgrid=True,
                gridcolor="#E9EEF5",
                zeroline=False,
                linecolor="#E2E8F0"
            )
            st.plotly_chart(
                fig,
                use_container_width=True,
                config={
                    "displaylogo": False,
                    "responsive": True,
                    "toImageButtonOptions": {
                        "format": "png",
                        "filename": "insightforge_visualization",
                        "height": 900,
                        "width": 1400,
                        "scale": 2
                    }
                }
            )

        if chart_data is not None and category is not None and not chart_data.empty:
            st.markdown(
                '<div class="section-heading">Automatic Insights</div>',
                unsafe_allow_html=True
            )

            insight_source = chart_data.dropna(subset=[metric]).copy()
            if not insight_source.empty:
                highest_row = insight_source.loc[insight_source[metric].idxmax()]
                lowest_row = insight_source.loc[insight_source[metric].idxmin()]
                total_value = pd.to_numeric(
                    insight_source[metric], errors="coerce"
                ).sum()
                highest_value = float(highest_row[metric])
                share = (
                    (highest_value / total_value) * 100
                    if total_value and aggregation == "Sum"
                    else None
                )

                insight_cols = st.columns(3)
                with insight_cols[0]:
                    insight_card(
                        "TOP PERFORMING CATEGORY",
                        str(highest_row[category]),
                        f"{metric}: {highest_value:,.2f}"
                    )
                with insight_cols[1]:
                    insight_card(
                        "LOWEST PERFORMING CATEGORY",
                        str(lowest_row[category]),
                        f"{metric}: {float(lowest_row[metric]):,.2f}"
                    )
                with insight_cols[2]:
                    if share is not None:
                        insight_card(
                            "TOP CATEGORY CONTRIBUTION",
                            f"{share:.1f}%",
                            f"Share of total {metric.lower()}"
                        )
                    else:
                        spread = highest_value - float(lowest_row[metric])
                        insight_card(
                            "PERFORMANCE GAP",
                            f"{spread:,.2f}",
                            f"Difference in {metric.lower()} between top and lowest"
                        )

                if comparison_mode and comparison_metric and comparison_metric in chart_data:
                    valid_comparison = chart_data[[metric, comparison_metric]].dropna()
                    if not valid_comparison.empty:
                        primary_total = pd.to_numeric(
                            valid_comparison[metric], errors="coerce"
                        ).sum()
                        secondary_total = pd.to_numeric(
                            valid_comparison[comparison_metric], errors="coerce"
                        ).sum()
                        difference = primary_total - secondary_total
                        st.caption(
                            f"Comparison summary · Total {metric}: {primary_total:,.2f} "
                            f"· Total {comparison_metric}: {secondary_total:,.2f} "
                            f"· Difference: {difference:,.2f}"
                        )

        if chart_data is not None:
            st.markdown(
                '<div class="section-heading">Chart Data</div>',
                unsafe_allow_html=True
            )
            st.dataframe(
                chart_data,
                use_container_width=True,
                hide_index=True
            )
            st.download_button(
                "⬇️ Download chart data",
                chart_data.to_csv(index=False).encode("utf-8"),
                "visual_analytics_data.csv",
                "text/csv",
                key="download_visual_analytics_csv"
            )
        elif chart_type in ["Histogram", "Box Plot", "Scatter Plot"] and fig is not None:
            st.caption("Use the chart toolbar to zoom, inspect values and export the visual as a PNG.")


# =========================================================
# AI DATA ASSISTANT – USER WORKSPACE
# =========================================================

elif page == "AI Data Assistant":
    page_heading(
        "AI Data Assistant",
        "Your conversational workspace for business questions and data insights"
    )

    if df is None:
        make_empty_state()
    else:
        # Keep the conversational history separate from the technical agent log.
        if "assistant_chat_history" not in st.session_state:
            st.session_state.assistant_chat_history = []

        left_panel, right_panel = st.columns([1.08, 0.92], gap="large")

        with left_panel:
            st.markdown("""
            <div style="background:linear-gradient(135deg,#102A56,#1D4ED8);
                        border-radius:18px;padding:22px;color:white;">
                <div style="font-size:11px;font-weight:700;letter-spacing:1px;
                            color:#BFDBFE;">INSIGHTFORGE INTELLIGENCE</div>
                <div style="font-size:23px;font-weight:800;margin-top:8px;">
                    Understand your data.
                </div>
                <div style="font-size:13px;color:#DBEAFE;margin-top:6px;">
                    Ask a business question and get a clear, data-backed answer.
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown('<div class="section-heading">Dataset at a glance</div>',
                        unsafe_allow_html=True)
            k1, k2 = st.columns(2)
            with k1:
                metric_card("RECORDS", f"{len(df):,}", "🗂️", "Rows available")
            with k2:
                metric_card("FIELDS", f"{len(df.columns):,}", "📋", "Columns available")

            if sales_column:
                metric_card(
                    "TOTAL SALES",
                    format_number(pd.to_numeric(df[sales_column], errors="coerce").sum()),
                    "💰",
                    str(sales_column)
                )

            st.markdown('<div class="section-heading">Explore your data</div>',
                        unsafe_allow_html=True)
            if sales_column and category_column:
                assistant_chart_data = (
                    df.groupby(category_column, dropna=False)[sales_column]
                    .sum().reset_index()
                    .sort_values(sales_column, ascending=False)
                )
                assistant_fig = px.bar(
                    assistant_chart_data.head(8),
                    x=category_column,
                    y=sales_column,
                    color=category_column,
                    color_discrete_sequence=[
                        "#2563EB", "#0D9488", "#8B5CF6",
                        "#F59E0B", "#EC4899", "#64748B"
                    ],
                    title=f"{sales_column} by {category_column}",
                    template="plotly_white"
                )
                assistant_fig.update_layout(
                    height=300, showlegend=False,
                    margin=dict(l=10, r=10, t=48, b=15),
                    paper_bgcolor="white", plot_bgcolor="white",
                    font=dict(family="Inter", color="#334155")
                )
                assistant_fig.update_traces(
                    hovertemplate="<b>%{x}</b><br>Sales: %{y:,.2f}<extra></extra>"
                )
                st.plotly_chart(
                    assistant_fig, use_container_width=True,
                    config={"displayModeBar": False},
                    key="assistant_overview_chart"
                )
            else:
                st.dataframe(df.head(6), use_container_width=True, hide_index=True)

            st.caption(
                f"Connected dataset: {st.session_state.upload_name or 'Uploaded CSV'}"
            )

        with right_panel:
            st.markdown("""
            <div style="background:#FFFFFF;border:1px solid #E5EAF2;
                        border-radius:16px;padding:18px 20px 12px 20px;">
                <div style="font-size:18px;font-weight:800;color:#172033;">
                    ✨ Ask AI Data Assistant
                </div>
                <div style="font-size:12px;color:#64748B;margin-top:5px;">
                    Ask questions in natural language. Answers are calculated
                    from your uploaded dataset.
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("**Try asking**")
            suggested_questions = [
                "Which region had the highest sales?",
                "What is the average sales?",
                "Which category had the lowest profit?"
            ]
            for suggestion_index, suggestion in enumerate(suggested_questions):
                if st.button(
                    suggestion,
                    key=f"assistant_suggestion_{suggestion_index}",
                    use_container_width=True
                ):
                    st.session_state.assistant_question = suggestion

            with st.form("assistant_question_form", clear_on_submit=True):
                question = st.text_input(
                    "Your question",
                    placeholder="e.g. Which region generated the highest sales?",
                    key="assistant_question"
                )
                analyze_clicked = st.form_submit_button(
                    "🚀 Analyse my data",
                    type="primary",
                    use_container_width=True
                )

            if analyze_clicked:
                if not question.strip():
                    st.warning("Please enter a question.")
                else:
                    current_numeric = df.select_dtypes(include="number").columns.tolist()
                    current_categorical = df.select_dtypes(
                        include=["object", "category", "bool"]
                    ).columns.tolist()

                    try:
                        with st.spinner("Analysing your question..."):
                            plan = create_plan(
                                question, current_numeric, current_categorical
                            )
                            st.session_state.last_result = {
                                "plan": plan,
                                "code": None,
                                "review": None,
                                "execution": None
                            }

                            generated_code = generate_code(plan)
                            st.session_state.last_result["code"] = generated_code

                            review = review_code(
                                plan, generated_code, df.columns.tolist()
                            )
                            st.session_state.last_result["review"] = review

                            execution = None
                            if review.get("approved"):
                                execution = execute_plan(plan, df)
                                st.session_state.last_result["execution"] = execution

                        success = bool((execution or {}).get("success"))
                        result = (execution or {}).get("result", {}) if success else {}

                        if success and plan.get("operation") == "summary":
                            st.markdown(
                                '<div class="section-heading">Dataset Summary</div>',
                                unsafe_allow_html=True
                            )

                            # Four compact KPI cards keep the summary aligned.
                            summary_kpis = st.columns(4)
                            missing_values = result.get("missing_values", {})
                            missing_total = sum(missing_values.values())

                            with summary_kpis[0]:
                                metric_card("TOTAL RECORDS", f"{result.get('rows', 0):,}",
                                            "🗂️", "Rows in dataset")
                            with summary_kpis[1]:
                                metric_card("TOTAL COLUMNS", f"{result.get('columns', 0):,}",
                                            "📋", "Available fields")
                            with summary_kpis[2]:
                                metric_card("MISSING CELLS", f"{missing_total:,}",
                                            "🧩", "Empty values")
                            with summary_kpis[3]:
                                metric_card("DUPLICATE ROWS",
                                            f"{result.get('duplicate_rows', 0):,}",
                                            "🔁", "Repeated records")

                            st.markdown(
                                '<div class="section-heading">Column Details</div>',
                                unsafe_allow_html=True
                            )
                            data_types = result.get("data_types", {})
                            column_details = pd.DataFrame([
                                {
                                    "Column": column,
                                    "Data Type": data_types.get(column, "Unknown"),
                                    "Missing Values": missing_values.get(column, 0)
                                }
                                for column in result.get("column_names", [])
                            ])
                            st.dataframe(column_details, use_container_width=True,
                                         hide_index=True)

                            numeric_summary = result.get("numeric_summary", {})
                            categorical_summary = result.get("categorical_summary", {})
                            stat_left, stat_right = st.columns(2, gap="large")

                            with stat_left:
                                st.markdown("**Numeric Statistics**")
                                if numeric_summary:
                                    numeric_table = pd.DataFrame(numeric_summary).T
                                    numeric_table.index.name = "Column"
                                    st.dataframe(numeric_table, use_container_width=True)
                                else:
                                    st.caption("No numeric columns available.")

                            with stat_right:
                                st.markdown("**Categorical Summary**")
                                if categorical_summary:
                                    categorical_table = pd.DataFrame(categorical_summary).T
                                    categorical_table.index.name = "Column"
                                    st.dataframe(categorical_table, use_container_width=True)
                                else:
                                    st.caption("No categorical columns available.")

                        if success:
                            operation = str(plan.get("operation", "")).lower()
                            labels = {
                                "max": "Highest", "maximum": "Highest",
                                "min": "Lowest", "minimum": "Lowest",
                                "mean": "Average", "average": "Average",
                                "sum": "Total", "count": "Count"
                            }
                            operation_label = labels.get(operation, operation.title())
                            if operation == "summary":
                                answer = (
                                    f"Your dataset contains {result.get('rows', 0)} records "
                                    f"and {result.get('columns', 0)} columns, with "
                                    f"{result.get('duplicate_rows', 0)} duplicate rows."
                                )
                            elif "category" in result and "value" in result:
                                answer = (
                                    f"{result['category']} recorded the {operation_label.lower()} "
                                    f"value of {format_number(result['value'])}."
                                )
                            elif "value" in result:
                                answer = (
                                    f"The {operation_label.lower()} value for "
                                    f"{plan.get('numeric_column', 'the selected field')} is "
                                    f"{format_number(result['value'])}."
                                )
                            else:
                                answer = f"Analysis completed. Result: {result}"
                            st.session_state.assistant_chat_history.append({
                                "question": question,
                                "answer": answer,
                                "result": result,
                                "operation": operation,
                                "success": True
                            })
                            st.session_state.analysis_history.append({
                                "Question": question,
                                "Operation": plan.get("operation"),
                                "Column": plan.get("numeric_column"),
                                "Result": str(result)
                            })
                        else:
                            error_message = (
                                (execution or {}).get("message")
                                or review.get("message")
                                or "The analysis could not be completed."
                            )
                            st.session_state.assistant_chat_history.append({
                                "question": question,
                                "answer": error_message,
                                "result": {},
                                "success": False
                            })
                    except Exception as exc:
                        st.error(f"Analysis could not be completed: {exc}")

            st.markdown('<div class="section-heading">Conversation</div>',
                        unsafe_allow_html=True)
            if st.session_state.assistant_chat_history:
                for chat_item in st.session_state.assistant_chat_history[-8:]:
                    with st.chat_message("user"):
                        st.write(chat_item["question"])
                    with st.chat_message("assistant"):
                        if chat_item["success"]:
                            st.success(chat_item["answer"])
                            # Summary details are already shown above in readable tables.
                            # Keep the conversation concise instead of repeating nested JSON.
                            if chat_item.get("result") and chat_item.get("operation") != "summary":
                                st.json(chat_item["result"])
                        else:
                            st.error(chat_item["answer"])
                if st.button("Clear conversation", key="clear_assistant_conversation"):
                    st.session_state.assistant_chat_history = []
                    st.rerun()
            else:
                st.info(
                    "Your answers will appear here. Start with one of the suggested "
                    "questions or type your own."
                )


# =========================================================
# AGENT MONITOR – TECHNICAL OBSERVABILITY
# =========================================================

elif page == "Agent Monitor":
    page_heading(
        "Agent Monitor",
        "Monitor orchestration, inspect agent activity and review execution history"
    )

    latest = st.session_state.last_result or {}
    latest_plan = latest.get("plan") or {}
    latest_review = latest.get("review") or {}
    latest_execution = latest.get("execution") or {}

    planner_done = bool(latest_plan)
    coder_done = bool(latest.get("code"))
    reviewer_done = bool(latest_review)
    executor_done = bool(latest_execution.get("success"))
    run_exists = bool(latest)

    total_runs = len(st.session_state.analysis_history)
    approval_text = (
        "Approved" if latest_review.get("approved")
        else ("Rejected" if latest_review else "Waiting")
    )
    completed_count = sum(
        [planner_done, coder_done, reviewer_done, executor_done]
    )

    # Premium light operations header
    st.markdown("""
    <div style="
        background:linear-gradient(115deg,#101B3C 0%,#243B75 58%,#4F46A5 100%);
        border-radius:20px;padding:24px 26px;color:#FFFFFF;
        margin:14px 0 20px 0;box-shadow:0 10px 28px rgba(30,41,90,.13);">
        <div style="display:flex;justify-content:space-between;align-items:center;
                    gap:16px;flex-wrap:wrap;">
            <div>
                <div style="font-size:10px;font-weight:800;letter-spacing:1.5px;
                            color:#C7D2FE;">INSIGHTFORGE AI&nbsp; / &nbsp;OBSERVABILITY</div>
                <div style="font-size:25px;font-weight:800;margin-top:8px;">
                    Multi-Agent Operations
                </div>
                <div style="font-size:13px;color:#DCE5FF;margin-top:5px;">
                    A technical view of how your AI analysis pipeline performs.
                </div>
            </div>
            <div style="background:rgba(16,185,129,.14);
                        border:1px solid rgba(110,231,183,.45);
                        color:#A7F3D0;border-radius:30px;padding:9px 14px;
                        font-size:11px;font-weight:800;white-space:nowrap;">
                ● SYSTEM READY
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Four concise monitoring KPIs — gradient appears only on hover
    st.markdown("""
    <style>
    .dw-monitor-kpi {
        position: relative;
        overflow: hidden;
        background: #FFFFFF;
        border: 1px solid #E6EAF1;
        border-radius: 15px;
        padding: 16px 17px;
        min-height: 118px;
        box-shadow: 0 3px 12px rgba(15,23,42,.035);
        transition: background .25s ease, border-color .25s ease,
                    box-shadow .25s ease, transform .25s ease;
    }
    .dw-monitor-kpi:hover {
        background: linear-gradient(135deg,#F2F6FF 0%,#FFFFFF 58%,#FBF5FF 100%);
        border-color: #B9CCF3;
        box-shadow: 0 9px 24px rgba(37,99,235,.13);
        transform: translateY(-3px);
    }
    .dw-monitor-kpi::before {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 4px;
        background: linear-gradient(90deg,#2563EB 0%,#06B6D4 52%,#D946EF 100%);
        opacity: 0;
        transition: opacity .25s ease;
    }
    .dw-monitor-kpi:hover::before {
        opacity: 1;
    }
    </style>
    """, unsafe_allow_html=True)

    kpi_specs = [
        ("ANALYSIS RUNS", str(total_runs), "All recorded requests", "#2563EB", "↗"),
        ("PIPELINE STAGES", f"{completed_count}/4", "Latest run progress", "#0D9488", "◈"),
        ("CODE REVIEW", approval_text, "Latest reviewer decision", "#8B5CF6", "✓"),
        ("EXECUTION", "Success" if executor_done else (
            "In progress" if run_exists else "No runs"
        ), "Latest executor status", "#D97706", "●")
    ]
    kpi_cols = st.columns(4)
    for col, (label, value, helper, accent, symbol) in zip(kpi_cols, kpi_specs):
        with col:
            st.markdown(f"""
            <div class="dw-monitor-kpi">
                <div style="display:flex;justify-content:space-between;
                            align-items:center;">
                    <span style="font-size:10px;font-weight:800;
                                 letter-spacing:1px;color:#64748B;">
                        {label}
                    </span>
                    <span style="font-size:21px;color:{accent};font-weight:700;">
                        {symbol}
                    </span>
                </div>
                <div style="font-size:27px;font-weight:850;color:#173B78;
                            margin-top:15px;line-height:1.15;">
                    {html.escape(value)}
                </div>
                <div style="font-size:11px;color:#8291A8;margin-top:8px;">
                    {helper}
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-heading">Agent workflow</div>',
                unsafe_allow_html=True)
    st.caption(
        "Follow each stage from planning through execution. Statuses reflect the latest run."
    )

    stages = [
        ("01", "Planner", "Creates the analysis plan", planner_done, "Plan ready"),
        ("02", "Coder", "Generates Python logic", coder_done, "Code generated"),
        ("03", "Reviewer", "Validates the generated logic", reviewer_done, approval_text),
        ("04", "Executor", "Runs the approved operation", executor_done,
         "Execution successful" if executor_done else "Not executed")
    ]

    stage_cols = st.columns(4, gap="small")
    for index, (col, stage) in enumerate(zip(stage_cols, stages)):
        number, name, description, done, detail = stage
        accent = ["#2563EB", "#0D9488", "#8B5CF6", "#D97706"][index]
        if done:
            pill_bg, pill_fg, pill_text = "#DCFCE7", "#15803D", "COMPLETED"
        elif index == 0 and not run_exists:
            pill_bg, pill_fg, pill_text = "#F1F5F9", "#64748B", "IDLE"
        else:
            pill_bg, pill_fg, pill_text = "#FFF7ED", "#C2410C", "WAITING"

        with col:
            st.markdown(f"""
            <div style="background:#FFFFFF;border:1px solid #E5EAF2;
                        border-top:4px solid {accent};border-radius:14px;
                        padding:15px 14px;min-height:154px;
                        box-shadow:0 3px 12px rgba(15,23,42,.035);">
                <div style="display:flex;justify-content:space-between;
                            align-items:center;gap:5px;">
                    <span style="font-size:11px;font-weight:800;color:{accent};
                                 letter-spacing:.7px;">STAGE {number}</span>
                    <span style="background:{pill_bg};color:{pill_fg};
                                 border-radius:20px;padding:4px 7px;
                                 font-size:9px;font-weight:800;">{pill_text}</span>
                </div>
                <div style="font-size:16px;font-weight:800;color:#172033;
                            margin-top:15px;">{name} Agent</div>
                <div style="font-size:11px;color:#64748B;line-height:1.5;
                            min-height:34px;margin-top:5px;">{description}</div>
                <div style="font-size:10px;font-weight:700;color:{accent};
                            margin-top:10px;">{html.escape(detail)}</div>
            </div>
            """, unsafe_allow_html=True)

    # Latest run summary is separated from the agent diagnostics.
    st.markdown('<div class="section-heading">Latest run overview</div>',
                unsafe_allow_html=True)
    overview_left, overview_right = st.columns([1.25, 0.75], gap="large")

    with overview_left:
        st.markdown("""
        <div style="background:#FFFFFF;border:1px solid #E5EAF2;
                    border-radius:15px;padding:17px 18px 10px 18px;">
            <div style="font-size:13px;font-weight:800;color:#172033;">
                Latest request
            </div>
            <div style="font-size:11px;color:#94A3B8;margin-top:4px;">
                The business question processed by the pipeline
            </div>
        </div>
        """, unsafe_allow_html=True)
        if run_exists:
            st.info(latest_plan.get("question", "Question details unavailable."))
            detail_a, detail_b = st.columns(2)
            with detail_a:
                st.caption("PLANNED OPERATION")
                st.code(str(latest_plan.get("operation", "—")))
            with detail_b:
                st.caption("NUMERIC FIELD")
                st.code(str(latest_plan.get("numeric_column", "—")))
        else:
            st.info("No run yet. Submit a question in AI Data Assistant to begin.")

    with overview_right:
        st.markdown("""
        <div style="background:#F8FAFC;border:1px solid #E5EAF2;
                    border-radius:15px;padding:17px 18px;">
            <div style="font-size:13px;font-weight:800;color:#172033;">
                Pipeline health
            </div>
            <div style="font-size:11px;color:#64748B;margin-top:5px;">
                Latest run stage completion
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.progress(completed_count / 4 if run_exists else 0)
        st.markdown(
            f"**{completed_count} of 4 stages completed**"
            if run_exists else "**Waiting for first analysis**"
        )
        if latest_review:
            if latest_review.get("approved"):
                st.success("Reviewer approved the generated operation.")
            else:
                st.error("Reviewer did not approve the generated operation.")
        elif run_exists:
            st.warning("Review status is not available.")
        else:
            st.caption("Stage information will appear after an analysis run.")

    st.markdown('<div class="section-heading">Agent diagnostics</div>',
                unsafe_allow_html=True)
    st.caption(
        "Technical payloads are grouped by agent. Expand only the details you need to inspect."
    )

    diag_left, diag_right = st.columns(2, gap="large")
    with diag_left:
        with st.expander("🧭 Planner · Analysis plan", expanded=False):
            if latest_plan:
                st.json(latest_plan)
            else:
                st.caption("Planner output will appear after a request.")

        with st.expander("💻 Coder · Generated Python", expanded=False):
            if latest.get("code"):
                st.code(latest["code"], language="python")
            else:
                st.caption("Generated code will appear after planning.")

    with diag_right:
        with st.expander("🛡️ Reviewer · Validation report", expanded=False):
            if latest_review:
                if latest_review.get("approved"):
                    st.success(latest_review.get("message", "Code review approved."))
                else:
                    st.error(latest_review.get("message", "Code review rejected."))
                st.json(latest_review)
            else:
                st.caption("Reviewer feedback will appear after code generation.")

        with st.expander("⚙️ Executor · Execution output", expanded=False):
            if latest_execution:
                if latest_execution.get("success"):
                    st.success("Execution completed successfully.")
                    st.json(latest_execution.get("result", {}))
                else:
                    st.error(
                        latest_execution.get("message", "Execution failed.")
                    )
                    st.json(latest_execution)
            elif latest_review and not latest_review.get("approved"):
                st.warning("Execution was not started because review did not pass.")
            else:
                st.caption("Execution output will appear after approval.")

    st.markdown('<div class="section-heading">Execution history</div>',
                unsafe_allow_html=True)
    if st.session_state.analysis_history:
        history_df = pd.DataFrame(st.session_state.analysis_history)
        st.dataframe(history_df, use_container_width=True, hide_index=True)
        st.download_button(
            "⬇️ Download execution history",
            history_df.to_csv(index=False).encode("utf-8"),
            "insightforge_execution_history.csv",
            "text/csv",
            key="download_agent_audit_history"
        )
    else:
        st.info("No execution history yet. Completed analyses will be recorded here.")


