from __future__ import annotations

from datetime import datetime
from io import BytesIO
from pathlib import Path
import hashlib
import html
import re

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# ============================================================
# METRIX | Commercial Intelligence Platform
# Local-first Streamlit application. All analysis runs in-session.
# ============================================================

st.set_page_config(
    page_title="METRIX | Commercial Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#14243B"
NAVY_2 = "#1D3554"
BLUE = "#3B82F6"
CYAN = "#21B8C7"
VIOLET = "#7967E8"
MINT = "#20B89A"
AMBER = "#E9A23B"
RED = "#D95D67"
INK = "#18283D"
MUTED = "#718096"
BG = "#F3F6FB"
WHITE = "#FFFFFF"
BORDER = "#E3EAF3"

st.markdown(
    f"""
    <style>
    :root {{
      --metrix-navy: {NAVY}; --metrix-blue: {BLUE}; --metrix-cyan: {CYAN};
      --metrix-ink: {INK}; --metrix-muted: {MUTED}; --metrix-bg: {BG};
    }}
    html, body, [class*="css"] {{ font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }}
    .stApp {{ background: radial-gradient(circle at 85% 0%, rgba(59,130,246,.075), transparent 26%), {BG}; color: {INK}; }}
    [data-testid="stAppViewContainer"] > .main {{ background: transparent; }}
    .block-container {{ max-width: 1500px; padding-top: 1.45rem; padding-bottom: 3rem; }}
    [data-testid="stSidebar"] {{ background: linear-gradient(180deg, #13243B 0%, #1C3554 58%, #172E4A 100%); border-right: 1px solid rgba(255,255,255,.08); }}
    [data-testid="stSidebar"] * {{ color: #EAF1FC; }}
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {{ color: #BCCBE0; }}
    [data-testid="stSidebar"] [data-testid="stFileUploader"] section {{ background: rgba(255,255,255,.08); border: 1px dashed rgba(255,255,255,.28); }}
    [data-testid="stSidebar"] [data-testid="stFileUploader"] small {{ color: #B8C7DB !important; }}
    [data-testid="stSidebar"] .stRadio label {{ padding: .4rem .55rem; border-radius: 9px; }}
    [data-testid="stSidebar"] .stRadio label:hover {{ background: rgba(255,255,255,.08); }}
    h1, h2, h3 {{ color: {NAVY}; letter-spacing: -.035em; }}
    h1 {{ font-weight: 800; }} h2 {{ font-weight: 760; }} h3 {{ font-weight: 720; }}
    p, li {{ color: {INK}; }}
    [data-testid="stMetric"] {{ background: linear-gradient(145deg, #FFFFFF 0%, #F8FAFE 100%); border: 1px solid {BORDER}; border-radius: 17px; padding: 16px 18px; box-shadow: 0 5px 18px rgba(24,49,81,.045); }}
    [data-testid="stMetricLabel"] {{ color: {MUTED} !important; font-size: .78rem !important; font-weight: 700 !important; text-transform: uppercase; letter-spacing: .065em; }}
    [data-testid="stMetricValue"] {{ color: {NAVY} !important; font-size: 1.7rem !important; font-weight: 800 !important; }}
    [data-testid="stMetricDelta"] {{ font-size: .8rem !important; }}
    .stButton button, .stDownloadButton button {{ border-radius: 11px; border: 0; background: linear-gradient(105deg, {BLUE}, #526FE5); color: white; font-weight: 750; padding: .58rem 1rem; box-shadow: 0 5px 14px rgba(59,130,246,.18); transition: transform .15s ease, box-shadow .15s ease; }}
    .stButton button:hover, .stDownloadButton button:hover {{ color: white; transform: translateY(-1px); box-shadow: 0 8px 20px rgba(59,130,246,.25); }}
    .stButton button:focus, .stDownloadButton button:focus {{ color: white; }}
    [data-testid="stTextInput"] input, [data-testid="stNumberInput"] input, [data-testid="stSelectbox"] div[data-baseweb="select"] {{ border-radius: 10px; }}
    [data-testid="stForm"] {{ background: rgba(255,255,255,.76); border: 1px solid {BORDER}; border-radius: 17px; padding: 18px; }}
    [data-testid="stDataFrame"] {{ border: 1px solid {BORDER}; border-radius: 14px; overflow: hidden; }}
    [data-testid="stExpander"] {{ border: 1px solid {BORDER}; border-radius: 13px; background: rgba(255,255,255,.7); }}
    hr {{ border-color: {BORDER}; }}
    .metrix-brand {{ display:flex; align-items:center; gap:11px; padding:.45rem .1rem 1.15rem; }}
    .metrix-mark {{ width:39px; height:39px; border-radius:13px; display:flex; align-items:center; justify-content:center; background:linear-gradient(140deg,{CYAN},{BLUE} 58%,{VIOLET}); color:#fff; font-size:22px; font-weight:900; box-shadow:0 7px 18px rgba(33,184,199,.28); }}
    .metrix-word {{ color:white; font-size:1.15rem; font-weight:850; letter-spacing:.13em; }}
    .metrix-sub {{ color:#AFC1D8; font-size:.64rem; letter-spacing:.13em; text-transform:uppercase; margin-top:1px; }}
    .hero {{ padding: 25px 28px; border-radius: 22px; color: white; background: radial-gradient(circle at 90% 14%, rgba(33,184,199,.32), transparent 24%), linear-gradient(118deg,#14243B 0%,#203F65 66%,#315A87 100%); box-shadow: 0 13px 33px rgba(20,36,59,.15); position:relative; overflow:hidden; }}
    .hero:after {{ content:""; position:absolute; width:220px; height:220px; right:-65px; bottom:-140px; border:1px solid rgba(255,255,255,.18); border-radius:50%; box-shadow:0 0 0 25px rgba(255,255,255,.035),0 0 0 52px rgba(255,255,255,.025); }}
    .hero-kicker {{ font-size:.69rem; font-weight:800; letter-spacing:.16em; text-transform:uppercase; color:#8EE5E6; margin-bottom:8px; }}
    .hero-title {{ font-size:2rem; font-weight:850; letter-spacing:-.045em; line-height:1.08; color:white; margin:0 0 8px; }}
    .hero-copy {{ color:#D4E1F1; font-size:.91rem; max-width:780px; margin:0; line-height:1.55; }}
    .hero-pill {{ display:inline-block; padding:5px 10px; border:1px solid rgba(255,255,255,.2); background:rgba(255,255,255,.08); color:#EAF3FF; border-radius:999px; font-size:.7rem; font-weight:700; margin-top:16px; }}
    .section-kicker {{ color:{BLUE}; text-transform:uppercase; font-weight:850; letter-spacing:.13em; font-size:.67rem; margin-bottom:4px; }}
    .section-title {{ color:{NAVY}; font-size:1.23rem; font-weight:820; letter-spacing:-.025em; margin-bottom:2px; }}
    .section-copy {{ color:{MUTED}; font-size:.83rem; margin-bottom:12px; }}
    .insight-card {{ background:white; border:1px solid {BORDER}; border-left:4px solid {BLUE}; border-radius:14px; padding:15px 17px; box-shadow:0 5px 15px rgba(24,49,81,.035); margin-bottom:10px; }}
    .insight-card.warning {{ border-left-color:{AMBER}; }} .insight-card.positive {{ border-left-color:{MINT}; }} .insight-card.critical {{ border-left-color:{RED}; }}
    .insight-title {{ color:{NAVY}; font-weight:800; font-size:.91rem; margin-bottom:4px; }}
    .insight-body {{ color:#526176; font-size:.83rem; line-height:1.52; }}
    .small-label {{ color:{MUTED}; text-transform:uppercase; letter-spacing:.1em; font-weight:800; font-size:.66rem; }}
    .soft-panel {{ background:linear-gradient(145deg,#FFFFFF,#F7FAFE); border:1px solid {BORDER}; border-radius:17px; padding:17px 19px; }}
    .report-sheet {{ background:white; border:1px solid {BORDER}; border-radius:18px; padding:25px; box-shadow:0 8px 24px rgba(24,49,81,.055); }}
    .report-pre {{ white-space:pre-wrap; word-break:normal; overflow-wrap:anywhere; margin:15px 0 0; padding:0; background:transparent; color:#35445A; border:0; font-family:inherit; font-size:.84rem; line-height:1.68; }}
    .status-dot {{ display:inline-block; width:7px; height:7px; border-radius:50%; background:{MINT}; margin-right:6px; }}
    .muted-note {{ color:{MUTED}; font-size:.76rem; }}
    [data-testid="stAlert"] {{ border-radius:12px; }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------- Helpers ----------------------------

def init_state():
    defaults = {
        "raw_df": None,
        "source_name": None,
        "source_key": None,
        "raw_sheets": None,
        "mapping": None,
        "analysis": None,
        "report_text": None,
        "currency": "₹",
        "dayfirst": True,
        "warning_days": 90,
        "inactive_days": 180,
        "source_mode": "single",
        "selected_sheet": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


init_state()


def section(kicker: str, title: str, copy: str | None = None):
    st.markdown(f'<div class="section-kicker">{html.escape(kicker)}</div><div class="section-title">{html.escape(title)}</div>', unsafe_allow_html=True)
    if copy:
        st.markdown(f'<div class="section-copy">{html.escape(copy)}</div>', unsafe_allow_html=True)


def hero(title: str, copy: str, pill: str = "COMMERCIAL INTELLIGENCE"):
    st.markdown(
        f'<div class="hero"><div class="hero-kicker">METRIX / {html.escape(pill)}</div><div class="hero-title">{html.escape(title)}</div><p class="hero-copy">{html.escape(copy)}</p><span class="hero-pill">◈ &nbsp; Evidence-led business analysis</span></div>',
        unsafe_allow_html=True,
    )


def insight(title: str, body: str, kind: str = "normal"):
    st.markdown(
        f'<div class="insight-card {html.escape(kind)}"><div class="insight-title">{html.escape(title)}</div><div class="insight-body">{html.escape(body)}</div></div>',
        unsafe_allow_html=True,
    )


def fmt_money(value, currency=None, decimals=0):
    currency = currency if currency is not None else st.session_state.currency
    if pd.isna(value):
        return "—"
    value = float(value)
    sign = "−" if value < 0 else ""
    value = abs(value)
    if value >= 10_000_000:
        return f"{sign}{currency}{value / 10_000_000:,.2f} Cr"
    if value >= 100_000:
        return f"{sign}{currency}{value / 100_000:,.2f} L"
    return f"{sign}{currency}{value:,.{decimals}f}"


def fmt_pct(value):
    return "—" if pd.isna(value) else f"{value:.1f}%"


def parse_numeric(series: pd.Series) -> pd.Series:
    if pd.api.types.is_numeric_dtype(series):
        return pd.to_numeric(series, errors="coerce")
    text = series.astype("string").str.strip()
    neg = text.str.match(r"^\(.*\)$", na=False)
    cleaned = text.str.replace(r"[₹$€£,\s]", "", regex=True).str.replace(r"[^0-9.\-]", "", regex=True)
    out = pd.to_numeric(cleaned, errors="coerce")
    return out.where(~neg, -out.abs())


def clean_label(series: pd.Series, fallback="Unspecified") -> pd.Series:
    return series.astype("string").str.strip().replace({"": pd.NA, "nan": pd.NA, "None": pd.NA, "<NA>": pd.NA}).fillna(fallback)


def detect_column(columns, patterns):
    lowered = {str(c).strip().lower(): c for c in columns}
    for pattern in patterns:
        for low, original in lowered.items():
            if low == pattern:
                return original
    for pattern in patterns:
        for low, original in lowered.items():
            if pattern in low:
                return original
    return None


def read_upload(file_bytes: bytes, filename: str):
    suffix = Path(filename).suffix.lower()
    if suffix == ".csv":
        try:
            return {"CSV": pd.read_csv(BytesIO(file_bytes), low_memory=False)}
        except UnicodeDecodeError:
            return {"CSV": pd.read_csv(BytesIO(file_bytes), encoding="latin-1", low_memory=False)}
    if suffix in (".xlsx", ".xlsm"):
        xls = pd.ExcelFile(BytesIO(file_bytes))
        return {sheet: pd.read_excel(xls, sheet_name=sheet) for sheet in xls.sheet_names}
    if suffix == ".xls":
        return {"Excel": pd.read_excel(BytesIO(file_bytes))}
    raise ValueError("Upload a CSV or Excel workbook (.xlsx, .xlsm, .xls).")


def synthetic_demo(seed=17):
    """Clearly synthetic example data for exploring METRIX safely."""
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2025-04-01", "2026-03-31", freq="D")
    customers = [f"DEMO-{i:03d}" for i in range(1, 81)]
    products = [f"SKU-{i:03d}" for i in range(1, 31)]
    channels = ["Distributor", "Direct", "Institutional"]
    categories = ["Core", "Premium", "Project"]
    regions = ["West", "North", "South", "East"]
    rows = []
    invoice_no = 100001
    for customer in customers:
        customer_weight = rng.lognormal(0.2, 0.7)
        order_count = int(np.clip(rng.poisson(7 * customer_weight), 1, 32))
        customer_channel = rng.choice(channels, p=[.58, .27, .15])
        region = rng.choice(regions)
        for _ in range(order_count):
            dt = rng.choice(dates)
            sku = rng.choice(products)
            qty = int(rng.integers(4, 180))
            price = float(rng.choice([850, 1100, 1450, 1800, 2200, 2700]))
            if dt >= pd.Timestamp("2026-01-01") and rng.random() < .12:
                qty = max(1, int(qty * .65))
            rows.append({
                "Invoice Date": dt,
                "Invoice No": f"INV-{invoice_no}",
                "Customer Code": customer,
                "Product Code": sku,
                "Quantity": qty,
                "Ex Factory Value": round(qty * price * customer_weight, 2),
                "Channel": customer_channel,
                "Product Group": rng.choice(categories),
                "Region": region,
            })
            invoice_no += 1
    demo = pd.DataFrame(rows)
    # Add a small set of realistic exceptions to demonstrate data-quality reporting.
    exceptions = demo.sample(min(15, len(demo)), random_state=seed).copy()
    exceptions["Invoice No"] = "C" + exceptions["Invoice No"].astype(str)
    exceptions["Ex Factory Value"] = -exceptions["Ex Factory Value"].abs()
    return pd.concat([demo, exceptions], ignore_index=True)


def analyze_data(frame: pd.DataFrame, mapping: dict, dayfirst: bool, warning_days: int, inactive_days: int):
    if frame is None or frame.empty:
        raise ValueError("The selected worksheet has no rows.")
    d = pd.DataFrame(index=frame.index)
    d["Date"] = pd.to_datetime(frame[mapping["date"]], errors="coerce", dayfirst=dayfirst)
    if mapping["revenue_mode"] == "field":
        d["Revenue"] = parse_numeric(frame[mapping["revenue"]])
    else:
        d["Quantity"] = parse_numeric(frame[mapping["quantity"]])
        d["Unit_Price"] = parse_numeric(frame[mapping["price"]])
        d["Revenue"] = d["Quantity"] * d["Unit_Price"]
    if mapping.get("quantity"):
        d["Quantity"] = parse_numeric(frame[mapping["quantity"]])
    elif "Quantity" not in d:
        d["Quantity"] = np.nan
    if mapping.get("invoice"):
        raw_invoice = frame[mapping["invoice"]].astype("string").str.strip()
        missing_invoice = raw_invoice.isna() | raw_invoice.eq("")
        d["Invoice"] = raw_invoice.fillna("")
        d.loc[missing_invoice, "Invoice"] = [f"ROW-{i}" for i in d.index[missing_invoice]]
        cancellation = d["Invoice"].astype(str).str.upper().str.startswith("C")
    else:
        d["Invoice"] = pd.Series([f"ROW-{i}" for i in range(len(d))], index=d.index)
        cancellation = pd.Series(False, index=d.index)
    for key in ["customer", "product", "channel", "category", "region"]:
        col = mapping.get(key)
        d[key.title()] = clean_label(frame[col]) if col else "Unspecified"
    d["Source_Row"] = np.arange(1, len(d) + 1)

    reasons = pd.Series("Included in sales", index=d.index, dtype="object")
    reasons.loc[cancellation] = "Cancellation invoice"
    reasons.loc[~cancellation & d["Date"].isna()] = "Invalid or missing date"
    reasons.loc[(reasons == "Included in sales") & d["Revenue"].isna()] = "Invalid or missing sales value"
    is_return = (d["Revenue"] < 0) | (d["Quantity"].fillna(1) < 0)
    reasons.loc[(reasons == "Included in sales") & is_return] = "Return / negative transaction"
    is_zero = d["Revenue"].fillna(0).eq(0)
    reasons.loc[(reasons == "Included in sales") & is_zero] = "Zero sales value"
    invalid_qty = d["Quantity"].notna() & d["Quantity"].le(0)
    reasons.loc[(reasons == "Included in sales") & invalid_qty] = "Non-positive quantity"
    d["Record_Status"] = reasons
    sales = d.loc[reasons == "Included in sales"].copy()
    exceptions = d.loc[reasons != "Included in sales"].copy()
    if sales.empty:
        raise ValueError("No positive, valid sales rows remain after cleaning. Check the date/value mapping and invoice cancellation format.")
    sales["Month"] = sales["Date"].dt.to_period("M").dt.to_timestamp()
    sales["Quarter"] = sales["Date"].dt.to_period("Q").astype(str)
    sales["Year"] = sales["Date"].dt.year

    latest_date = sales["Date"].max()
    earliest_date = sales["Date"].min()
    reference = latest_date.normalize()
    sales["Days_Inactive"] = (reference - sales["Date"].dt.normalize()).dt.days

    # Monthly trend
    monthly = sales.groupby("Month", as_index=False).agg(Revenue=("Revenue", "sum"), Quantity=("Quantity", "sum"), Invoices=("Invoice", "nunique"), Customers=("Customer", "nunique"))
    monthly = monthly.sort_values("Month")

    # Determine the latest fully elapsed calendar month; never compare an incomplete month as if it were complete.
    latest_period = latest_date.to_period("M")
    latest_month_end = latest_period.to_timestamp(how="end").normalize()
    last_complete = latest_period if latest_date.normalize() >= latest_month_end else latest_period - 1
    recent_periods = [last_complete - i for i in range(2, -1, -1)] if not pd.isna(last_complete) else []
    previous_periods = [last_complete - i for i in range(5, 2, -1)] if not pd.isna(last_complete) else []
    available_periods = set(sales["Date"].dt.to_period("M").unique())
    has_comparison = (
        bool(recent_periods)
        and all(p in available_periods for p in recent_periods + previous_periods)
        and earliest_date.normalize() <= previous_periods[0].to_timestamp(how="start").normalize()
    )

    if has_comparison:
        recent_start, recent_end = recent_periods[0], recent_periods[-1]
        previous_start, previous_end = previous_periods[0], previous_periods[-1]
        recent = sales[sales["Date"].dt.to_period("M").between(recent_start, recent_end)]
        previous = sales[sales["Date"].dt.to_period("M").between(previous_start, previous_end)]
        recent_total, previous_total = recent["Revenue"].sum(), previous["Revenue"].sum()
        growth_3m = ((recent_total / previous_total) - 1) * 100 if previous_total else np.nan
        recent_month_label = f"{recent_start} to {recent_end}"
        previous_month_label = f"{previous_start} to {previous_end}"
    else:
        recent, previous = sales.iloc[0:0], sales.iloc[0:0]
        recent_total = previous_total = growth_3m = np.nan
        recent_month_label = previous_month_label = "Not enough complete months"

    # Customer intelligence
    customer_sales = sales.loc[sales["Customer"] != "Unspecified"].copy()
    customer = customer_sales.groupby("Customer", as_index=False).agg(
        Revenue=("Revenue", "sum"), Units=("Quantity", "sum"),
        Invoices=("Invoice", "nunique"), First_Purchase=("Date", "min"),
        Last_Purchase=("Date", "max"), Active_Months=("Month", "nunique"),
        Product_Count=("Product", "nunique"),
    )
    customer["Days_Inactive"] = (reference - customer["Last_Purchase"].dt.normalize()).dt.days
    customer["Avg_Invoice_Value"] = customer["Revenue"] / customer["Invoices"].replace(0, np.nan)
    customer["Revenue_Share_%"] = customer["Revenue"] / sales["Revenue"].sum() * 100
    customer["Status"] = np.select(
        [customer["Days_Inactive"] >= inactive_days, customer["Days_Inactive"] >= warning_days],
        ["Inactive", "Watchlist"], default="Active",
    )
    customer["Recent_3M_Revenue"] = 0.0
    customer["Previous_3M_Revenue"] = 0.0
    customer["Change_3M_%"] = np.nan
    if has_comparison and not customer.empty:
        r = recent.groupby("Customer")["Revenue"].sum()
        p = previous.groupby("Customer")["Revenue"].sum()
        customer["Recent_3M_Revenue"] = customer["Customer"].map(r).fillna(0)
        customer["Previous_3M_Revenue"] = customer["Customer"].map(p).fillna(0)
        mask = customer["Previous_3M_Revenue"] > 0
        customer.loc[mask, "Change_3M_%"] = (customer.loc[mask, "Recent_3M_Revenue"] / customer.loc[mask, "Previous_3M_Revenue"] - 1) * 100
    customer = customer.sort_values("Revenue", ascending=False)
    customer["Cumulative_Revenue_Share_%"] = customer["Revenue_Share_%"].cumsum()

    # Invoice / order metrics. These are count-based, not necessarily distinct purchase events if invoice IDs are not reliable.
    invoice = sales.groupby("Invoice", as_index=False).agg(Revenue=("Revenue", "sum"), Date=("Date", "min"), Customers=("Customer", "nunique"))

    # Product portfolio intelligence
    product_sales = sales.loc[sales["Product"] != "Unspecified"].copy()
    product = product_sales.groupby("Product", as_index=False).agg(
        Revenue=("Revenue", "sum"), Units=("Quantity", "sum"),
        Invoices=("Invoice", "nunique"), Customers=("Customer", "nunique"),
        Avg_Selling_Value=("Revenue", "sum"),
    )
    product["Avg_Selling_Value"] = product["Revenue"] / product["Units"].replace(0, np.nan)
    product["Revenue_Share_%"] = product["Revenue"] / sales["Revenue"].sum() * 100
    product = product.sort_values("Revenue", ascending=False)
    product["Cumulative_Revenue_Share_%"] = product["Revenue_Share_%"].cumsum()
    product["ABC_Class"] = np.select([product["Cumulative_Revenue_Share_%"] <= 80, product["Cumulative_Revenue_Share_%"] <= 95], ["A", "B"], default="C")
    product["Recent_3M_Revenue"] = 0.0
    product["Previous_3M_Revenue"] = 0.0
    product["Change_3M_%"] = np.nan
    if has_comparison and not product.empty:
        rp = recent.groupby("Product")["Revenue"].sum()
        pp = previous.groupby("Product")["Revenue"].sum()
        product["Recent_3M_Revenue"] = product["Product"].map(rp).fillna(0)
        product["Previous_3M_Revenue"] = product["Product"].map(pp).fillna(0)
        mask = product["Previous_3M_Revenue"] > 0
        product.loc[mask, "Change_3M_%"] = (product.loc[mask, "Recent_3M_Revenue"] / product.loc[mask, "Previous_3M_Revenue"] - 1) * 100

    def group_summary(field):
        if field not in sales.columns:
            return pd.DataFrame()
        grouped_sales = sales.loc[sales[field] != "Unspecified"].copy()
        if grouped_sales.empty:
            return pd.DataFrame()
        out = grouped_sales.groupby(field, as_index=False, dropna=False).agg(
            Revenue=("Revenue", "sum"), Quantity=("Quantity", "sum"),
            Invoices=("Invoice", "nunique"), Customers=("Customer", "nunique"),
        ).sort_values("Revenue", ascending=False)
        out["Revenue_Share_%"] = out["Revenue"] / sales["Revenue"].sum() * 100
        if has_comparison:
            rg = recent.loc[recent[field] != "Unspecified"].groupby(field)["Revenue"].sum()
            pg = previous.loc[previous[field] != "Unspecified"].groupby(field)["Revenue"].sum()
            out["Recent_3M_Revenue"] = out[field].map(rg).fillna(0)
            out["Previous_3M_Revenue"] = out[field].map(pg).fillna(0)
            mask = out["Previous_3M_Revenue"] > 0
            out["Change_3M_%"] = np.nan
            out.loc[mask, "Change_3M_%"] = (out.loc[mask, "Recent_3M_Revenue"] / out.loc[mask, "Previous_3M_Revenue"] - 1) * 100
        return out

    channel = group_summary("Channel")
    category = group_summary("Category")
    region = group_summary("Region")

    # Data quality and exclusions summary
    exception_counts = exceptions["Record_Status"].value_counts().to_dict()
    quality = {
        "raw_rows": int(len(frame)),
        "sales_rows": int(len(sales)),
        "exception_rows": int(len(exceptions)),
        "customer_missing_rows": int((sales["Customer"] == "Unspecified").sum()),
        "product_missing_rows": int((sales["Product"] == "Unspecified").sum()),
        "earliest_date": earliest_date,
        "latest_date": latest_date,
        "exception_counts": exception_counts,
        "sales_row_share": len(sales) / len(frame) * 100 if len(frame) else 0,
    }
    total_revenue = float(sales["Revenue"].sum())
    sorted_customer = customer.sort_values("Revenue", ascending=False)
    top5_share = float(sorted_customer.head(5)["Revenue"].sum() / total_revenue * 100) if total_revenue else 0
    top10_share = float(sorted_customer.head(10)["Revenue"].sum() / total_revenue * 100) if total_revenue else 0

    return {
        "sales": sales, "exceptions": exceptions, "monthly": monthly,
        "customers": customer, "products": product, "invoices": invoice,
        "channel": channel, "category": category, "region": region,
        "quality": quality, "total_revenue": total_revenue,
        "total_units": float(sales["Quantity"].sum(min_count=1)) if sales["Quantity"].notna().any() else np.nan,
        "invoice_count": int(sales["Invoice"].nunique()),
        "customer_count": int(sales.loc[sales["Customer"] != "Unspecified", "Customer"].nunique()),
        "product_count": int(sales.loc[sales["Product"] != "Unspecified", "Product"].nunique()),
        "reference_date": reference,
        "earliest_date": earliest_date,
        "latest_date": latest_date,
        "has_comparison": has_comparison,
        "recent_period_label": recent_month_label,
        "previous_period_label": previous_month_label,
        "recent_total": recent_total,
        "previous_total": previous_total,
        "growth_3m": growth_3m,
        "top5_share": top5_share,
        "top10_share": top10_share,
        "warning_days": warning_days,
        "inactive_days": inactive_days,
    }


def build_report(a: dict, source_name: str, currency: str):
    q = a["quality"]
    sales = a["sales"]
    customer = a["customers"]
    product = a["products"]
    lines = []
    lines.append("METRIX | COMMERCIAL INTELLIGENCE REPORT")
    lines.append("=" * 54)
    lines.append(f"Source: {source_name}")
    lines.append(f"Generated: {datetime.now().strftime('%d %b %Y, %H:%M')}")
    lines.append(f"Sales period covered: {a['earliest_date']:%d %b %Y} to {a['latest_date']:%d %b %Y}")
    lines.append("Basis: Valid positive sales transactions; exclusions are listed separately.")
    lines.append("")
    lines.append("1. EXECUTIVE SUMMARY")
    lines.append("-" * 30)
    lines.append(f"Recorded positive sales value: {currency}{a['total_revenue']:,.2f}")
    lines.append(f"Invoices: {a['invoice_count']:,} | Customers with identifiers: {a['customer_count']:,} | Products with identifiers: {a['product_count']:,}")
    lines.append(f"Valid sales rows: {q['sales_rows']:,} of {q['raw_rows']:,} source rows ({q['sales_row_share']:.1f}%).")
    if a["has_comparison"]:
        trend = "increased" if a["growth_3m"] > 0 else "decreased" if a["growth_3m"] < 0 else "was unchanged"
        lines.append(f"Recent 3 complete months ({a['recent_period_label']}) {trend} by {abs(a['growth_3m']):.1f}% versus the preceding 3 complete months ({a['previous_period_label']}).")
    else:
        lines.append("A like-for-like 3-month trend is not shown because six complete calendar months were not available in the selected data.")
    lines.append("")
    lines.append("2. CUSTOMER INTELLIGENCE")
    lines.append("-" * 30)
    if not customer.empty:
        top = customer.iloc[0]
        lines.append(f"Largest customer by recorded sales: {top['Customer']} ({currency}{top['Revenue']:,.2f}; {top['Revenue_Share_%']:.1f}% of sales).")
        lines.append(f"Top 5 customers contribute {a['top5_share']:.1f}% of sales; top 10 contribute {a['top10_share']:.1f}%. This measures concentration, not credit risk.")
        inactive = customer[customer["Status"] == "Inactive"]
        watch = customer[customer["Status"] == "Watchlist"]
        lines.append(f"At the data end date, {len(inactive):,} customers were inactive for at least {a['inactive_days']} days; {len(watch):,} were on the watchlist ({a['warning_days']}–{a['inactive_days'] - 1} days since last purchase).")
        if not inactive.empty:
            lines.append("Highest-value inactive accounts (historical sales in this file):")
            for _, row in inactive.sort_values("Revenue", ascending=False).head(5).iterrows():
                lines.append(f"  • {row['Customer']}: {currency}{row['Revenue']:,.2f}; last purchase {row['Last_Purchase']:%d %b %Y}; {int(row['Days_Inactive'])} days inactive.")
        if a["has_comparison"]:
            declining = customer[(customer["Previous_3M_Revenue"] > 0) & (customer["Change_3M_%"] <= -30)].sort_values("Previous_3M_Revenue", ascending=False)
            lines.append(f"Customers with a 30%+ decline in the comparable 3-month window: {len(declining):,}.")
            for _, row in declining.head(5).iterrows():
                lines.append(f"  • {row['Customer']}: {row['Change_3M_%']:.1f}% change; prior window {currency}{row['Previous_3M_Revenue']:,.2f}, recent window {currency}{row['Recent_3M_Revenue']:,.2f}.")
    else:
        lines.append("No customer identifier was mapped; customer-level analysis is unavailable.")
    lines.append("")
    lines.append("3. PRODUCT PORTFOLIO")
    lines.append("-" * 30)
    if not product.empty:
        for _, row in product.head(5).iterrows():
            lines.append(f"Top product {row['Product']}: {currency}{row['Revenue']:,.2f} ({row['Revenue_Share_%']:.1f}% share), {row['Units']:,.0f} units, ABC class {row['ABC_Class']}.")
        class_counts = product["ABC_Class"].value_counts().to_dict()
        lines.append(f"ABC portfolio: A={class_counts.get('A',0)} products, B={class_counts.get('B',0)}, C={class_counts.get('C',0)}. ABC classes are assigned by cumulative sales value using 80% / 95% breakpoints.")
        if a["has_comparison"]:
            declining_products = product[(product["Previous_3M_Revenue"] > 0) & (product["Change_3M_%"] <= -30)].sort_values("Previous_3M_Revenue", ascending=False)
            lines.append(f"Products with a 30%+ decline in the comparable 3-month window: {len(declining_products):,}.")
            for _, row in declining_products.head(5).iterrows():
                lines.append(f"  • {row['Product']}: {row['Change_3M_%']:.1f}% change.")
    else:
        lines.append("No product identifier was mapped; product-level analysis is unavailable.")
    lines.append("")
    lines.append("4. CHANNEL / CATEGORY / REGION")
    lines.append("-" * 30)
    for label, key in [("Channel", "channel"), ("Category", "category"), ("Region", "region")]:
        group = a[key]
        if not group.empty:
            lines.append(f"{label} contribution:")
            for _, row in group.head(8).iterrows():
                lines.append(f"  • {row.iloc[0]}: {currency}{row['Revenue']:,.2f} ({row['Revenue_Share_%']:.1f}% share); {int(row['Invoices']):,} invoices; {int(row['Customers']):,} customers.")
        else:
            lines.append(f"{label}: not available or not mapped.")
    lines.append("")
    lines.append("5. MANAGEMENT ACTION AGENDA")
    lines.append("-" * 30)
    actions = []
    if a["top5_share"] >= 50:
        actions.append("High customer concentration: prepare account-specific retention plans for the largest accounts and track concentration monthly.")
    elif a["top5_share"] >= 30:
        actions.append("Moderate customer concentration: monitor the largest accounts and build a wider base of repeat customers.")
    if len(customer) and (customer["Status"] == "Inactive").any():
        actions.append(f"Validate the {int((customer['Status'] == 'Inactive').sum())} inactive accounts with sales owners; distinguish lost accounts from seasonal or project-based buyers before assigning recovery targets.")
    if a["has_comparison"] and a["growth_3m"] < 0:
        actions.append("Recent comparable-period sales are below the previous period: decompose the decline by customer, product and channel before changing targets or stock commitments.")
    if a["has_comparison"] and a["growth_3m"] > 0:
        actions.append("Recent comparable-period sales are growing: identify the customers and products driving the increase and test whether it is broad-based.")
    if not product.empty and (product["ABC_Class"] == "A").any():
        actions.append("Protect A-class products through availability and pricing discipline; review C-class items for low velocity, substitution and portfolio rationalisation.")
    if q["customer_missing_rows"] > 0:
        actions.append(f"Improve customer master mapping: {q['customer_missing_rows']:,} valid sales rows have no customer identifier and cannot contribute to account-level retention analysis.")
    if q["exception_rows"] > 0:
        actions.append(f"Reconcile {q['exception_rows']:,} excluded rows against source-system definitions before using this report for financial close or incentive settlement.")
    if not actions:
        actions.append("Maintain a monthly commercial review covering sales trend, customer activity, product mix and data quality.")
    for i, action in enumerate(actions, 1):
        lines.append(f"{i}. {action}")
    lines.append("")
    lines.append("6. DATA QUALITY, DEFINITIONS & LIMITATIONS")
    lines.append("-" * 30)
    lines.append(f"Source rows: {q['raw_rows']:,}; included positive sales rows: {q['sales_rows']:,}; excluded rows: {q['exception_rows']:,}.")
    lines.append(f"Valid sales rows without a customer identifier: {q['customer_missing_rows']:,}; without a product identifier: {q['product_missing_rows']:,}.")
    for reason, count in sorted(q["exception_counts"].items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"Excluded — {reason}: {count:,} rows.")
    lines.append("Sales value is calculated from the mapped sales-value field, or quantity × unit price. Only positive, valid sales rows are included in the main commercial analysis.")
    lines.append("Returns, cancellation invoices, zero-value rows and invalid rows are excluded from the positive-sales metrics and listed as exceptions. This report is not a reconciled net-sales statement.")
    lines.append("Customer activity labels use the configured day thresholds and the latest valid transaction date in this dataset. They do not prove that an account is lost; buying cadence and seasonality should be reviewed.")
    lines.append("The 3-month comparison uses the latest three fully elapsed calendar months against the preceding three fully elapsed calendar months. Partial months are not treated as complete.")
    lines.append("ABC classification is a sales-value segmentation, not a profitability or strategic-importance ranking. Margin, credit exposure, stock availability and approved scheme rules are not inferred.")
    lines.append("No forecast, fraud determination, lost-revenue estimate or incentive payout is generated. These require additional validated inputs and approved business rules.")
    lines.append("")
    lines.append("END OF REPORT | METRIX")
    return "\n".join(lines)


def build_html_report(report_text: str, source_name: str):
    escaped = html.escape(report_text)
    return f"""<!doctype html><html><head><meta charset='utf-8'><title>METRIX Report</title>
    <style>body{{margin:0;background:#f3f6fb;color:#18283d;font-family:Inter,Segoe UI,Arial,sans-serif}}.wrap{{max-width:1050px;margin:38px auto;background:white;border:1px solid #e3eaf3;border-radius:22px;padding:42px 50px;box-shadow:0 14px 40px rgba(20,36,59,.08)}}.brand{{color:#3b82f6;font-size:12px;letter-spacing:3px;font-weight:800}}h1{{color:#14243b;font-size:30px;margin:8px 0}}.meta{{color:#718096;font-size:13px;margin-bottom:30px}}pre{{white-space:pre-wrap;word-break:normal;line-height:1.65;font-family:Inter,Segoe UI,Arial,sans-serif;font-size:14px;color:#35445a}}.foot{{border-top:1px solid #e3eaf3;padding-top:16px;color:#718096;font-size:11px;margin-top:28px}}</style></head>
    <body><div class='wrap'><div class='brand'>◈ METRIX / COMMERCIAL INTELLIGENCE</div><h1>Management Intelligence Report</h1><div class='meta'>Source: {html.escape(source_name)} · Generated {datetime.now().strftime('%d %b %Y, %H:%M')}</div><pre>{escaped}</pre><div class='foot'>Confidential business analysis · Generated from the selected dataset in METRIX</div></div></body></html>"""


def build_excel_export(a: dict):
    out = BytesIO()
    with pd.ExcelWriter(out, engine="xlsxwriter", datetime_format="dd-mmm-yyyy", date_format="dd-mmm-yyyy") as writer:
        a["monthly"].to_excel(writer, sheet_name="Monthly Trend", index=False)
        a["customers"].to_excel(writer, sheet_name="Customer Intelligence", index=False)
        a["products"].to_excel(writer, sheet_name="Product Intelligence", index=False)
        if not a["channel"].empty: a["channel"].to_excel(writer, sheet_name="Channel", index=False)
        if not a["category"].empty: a["category"].to_excel(writer, sheet_name="Category", index=False)
        if not a["region"].empty: a["region"].to_excel(writer, sheet_name="Region", index=False)
        a["exceptions"].to_excel(writer, sheet_name="Exceptions", index=False)
        quality = pd.DataFrame([{"Metric": k, "Value": str(v)} for k, v in a["quality"].items() if k != "exception_counts"])
        pd.concat([quality, pd.DataFrame([{"Metric": f"Excluded: {k}", "Value": v} for k, v in a["quality"]["exception_counts"].items()])], ignore_index=True).to_excel(writer, sheet_name="Data Quality", index=False)
        for sheet_name, worksheet in writer.sheets.items():
            worksheet.freeze_panes(1, 0)
            worksheet.autofilter(0, 0, max(1, worksheet.dim_rowmax), max(0, worksheet.dim_colmax))
            worksheet.set_row(0, 24)
            worksheet.set_column(0, max(0, worksheet.dim_colmax), 18)
            header_fmt = writer.book.add_format({"bold": True, "font_color": "white", "bg_color": "#1D3554", "border": 0, "text_wrap": True, "valign": "vcenter"})
            # Style the header row across the used columns.
            if worksheet.dim_colmax >= 0:
                worksheet.set_row(0, 28, header_fmt)
    out.seek(0)
    return out.getvalue()


def render_table(df: pd.DataFrame, currency_columns=None, percent_columns=None, max_rows=20):
    if df is None or df.empty:
        st.info("No mapped data is available for this analysis.")
        return
    view = df.head(max_rows).copy()
    for col in currency_columns or []:
        if col in view.columns:
            view[col] = view[col].map(lambda x: fmt_money(x))
    for col in percent_columns or []:
        if col in view.columns:
            view[col] = view[col].map(fmt_pct)
    st.dataframe(view, use_container_width=True, hide_index=True)


# ---------------------------- Sidebar ----------------------------
with st.sidebar:
    st.markdown('<div class="metrix-brand"><div class="metrix-mark">◈</div><div><div class="metrix-word">METRIX</div><div class="metrix-sub">Retail business intelligence</div></div></div>', unsafe_allow_html=True)
    st.markdown("<div style='height:1px;background:rgba(255,255,255,.13);margin:0 0 17px'></div>", unsafe_allow_html=True)
    st.markdown("<div class='small-label' style='color:#8FA6C2'>WORKSPACE</div>", unsafe_allow_html=True)
    page = st.radio(
        "Navigation",
        ["Overview", "Data Setup", "Customers", "Products", "Channels & Regions", "Management Report", "Rule Studio", "Data Quality & Export"],
        label_visibility="collapsed",
        format_func=lambda x: {
            "Overview": "◫  Executive Overview",
            "Data Setup": "⚙  Data Setup",
            "Customers": "◎  Customer Intelligence",
            "Products": "◇  Product Intelligence",
            "Channels & Regions": "⇄  Channel & Region",
            "Management Report": "▤  Management Report",
            "Rule Studio": "⌘  Rule Studio",
            "Data Quality & Export": "⇩  Data & Export",
        }[x],
    )
    st.markdown("<div style='height:1px;background:rgba(255,255,255,.13);margin:14px 0'></div>", unsafe_allow_html=True)
    st.markdown("<div class='small-label' style='color:#8FA6C2'>DATA SOURCE</div>", unsafe_allow_html=True)
    uploaded = st.file_uploader("Upload sales workbook", type=["xlsx", "xlsm", "xls", "csv"], help="Files are processed by this app session. For confidential company files, run METRIX locally or in an approved private environment.")
    if uploaded is not None:
        file_bytes = uploaded.getvalue()
        file_key = hashlib.sha256(file_bytes).hexdigest()
        if st.session_state.source_key != file_key:
            try:
                sheets = read_upload(file_bytes, uploaded.name)
                st.session_state.raw_sheets = sheets
                st.session_state.source_key = file_key
                st.session_state.source_name = uploaded.name
                st.session_state.raw_df = next(iter(sheets.values()))
                st.session_state.selected_sheet = next(iter(sheets.keys()))
                st.session_state.mapping = None
                st.session_state.analysis = None
                st.success("Workbook loaded")
            except Exception as exc:
                st.error(f"Could not read file: {exc}")
    if uploaded is None and st.button("Load synthetic demo", use_container_width=True):
        demo = synthetic_demo()
        st.session_state.raw_sheets = {"Synthetic Demo": demo}
        st.session_state.raw_df = demo
        st.session_state.source_name = "METRIX_Synthetic_Demo.xlsx"
        st.session_state.source_key = "synthetic-demo"
        st.session_state.selected_sheet = "Synthetic Demo"
        st.session_state.mapping = None
        st.session_state.analysis = None
    st.markdown("<div style='height:1px;background:rgba(255,255,255,.13);margin:15px 0'></div>", unsafe_allow_html=True)
    st.markdown("<div class='small-label' style='color:#8FA6C2'>REPORT SETTINGS</div>", unsafe_allow_html=True)
    st.session_state.currency = st.selectbox("Currency symbol", ["₹", "₹ (INR)", "$", "£", "€", "AED", "—"], index=0).replace(" (INR)", "")
    st.session_state.warning_days = st.selectbox("Customer watchlist after", [30, 45, 60, 75, 90, 120, 150, 180], index=4, format_func=lambda x: f"{x} days")
    inactive_options = [x for x in [90, 120, 150, 180, 210, 240, 270, 365] if x > st.session_state.warning_days]
    if not inactive_options:
        inactive_options = [st.session_state.warning_days + 30]
    current_inactive = st.session_state.inactive_days if st.session_state.inactive_days in inactive_options else inactive_options[0]
    st.session_state.inactive_days = st.selectbox("Inactive after", inactive_options, index=inactive_options.index(current_inactive), format_func=lambda x: f"{x} days")
    st.caption("Set activity thresholds to match your normal customer ordering cycle.")
    st.markdown("<div style='height:1px;background:rgba(255,255,255,.13);margin:15px 0'></div>", unsafe_allow_html=True)
    if st.session_state.raw_df is not None:
        st.markdown(f"<div style='font-size:.72rem;color:#AFC1D8'>CURRENT SOURCE</div><div style='font-size:.82rem;color:white;font-weight:700;overflow-wrap:anywhere'>{html.escape(str(st.session_state.source_name))}</div>", unsafe_allow_html=True)
        status = "Analysis ready" if st.session_state.analysis is not None else "Mapping required"
        st.markdown(f"<div style='margin-top:9px;font-size:.7rem;color:#AFC1D8'><span class='status-dot'></span>{status}</div>", unsafe_allow_html=True)
    st.markdown("<div style='margin-top:22px;color:#93A8C2;font-size:.67rem;line-height:1.5'>METRIX · PRIVATE WORKSPACE<br>Build 1.0 · Local-first analysis</div>", unsafe_allow_html=True)


# ---------------------------- Main router ----------------------------
source_loaded = st.session_state.raw_df is not None
analysis = st.session_state.analysis

if not source_loaded:
    hero("Turn sales data into commercial decisions.", "METRIX transforms a sales workbook into a structured management view: performance, customer activity, product mix, channel contribution, data quality and an evidence-led written report.", "YOUR BUSINESS, BETTER UNDERSTOOD")
    st.write("")
    a, b, c = st.columns(3)
    with a:
        st.markdown("<div class='soft-panel'><div class='small-label'>01 / CONNECT</div><h3 style='margin:8px 0 5px'>Bring your sales data</h3><div class='muted-note'>Upload an Excel or CSV file, select the worksheet and map its columns.</div></div>", unsafe_allow_html=True)
    with b:
        st.markdown("<div class='soft-panel'><div class='small-label'>02 / UNDERSTAND</div><h3 style='margin:8px 0 5px'>Find the signals</h3><div class='muted-note'>Explore customer activity, portfolio mix, monthly movement and channel concentration.</div></div>", unsafe_allow_html=True)
    with c:
        st.markdown("<div class='soft-panel'><div class='small-label'>03 / ACT</div><h3 style='margin:8px 0 5px'>Create a management report</h3><div class='muted-note'>Generate written findings, actions, caveats and Excel analysis schedules.</div></div>", unsafe_allow_html=True)
    st.markdown("")
    st.info("Upload a CSV / Excel workbook in the sidebar, or load the synthetic demo to explore METRIX. The demo contains invented data only.")
    st.markdown("**Designed for commercial teams:** revenue analysis, account monitoring, product portfolio review, channel performance and repeatable management reporting.")
    st.markdown("**Important:** do not upload confidential company information to a public or unapproved hosted instance. Run sensitive files locally or in an environment explicitly approved by the company.")

elif page == "Data Setup":
    hero("Set up your source data.", "Choose the worksheet, confirm what each column means, and run the analysis. METRIX does not assume a fixed ERP export layout.", "DATA CONFIGURATION")
    sheets = st.session_state.raw_sheets or {"Data": st.session_state.raw_df}
    sheet_names = list(sheets.keys())
    if len(sheet_names) > 1:
        selected = st.radio("Workbook structure", ["Use one worksheet", "Combine all worksheets"], horizontal=True, index=0)
        if selected == "Use one worksheet":
            sheet = st.selectbox("Worksheet", sheet_names, index=sheet_names.index(st.session_state.selected_sheet) if st.session_state.selected_sheet in sheet_names else 0)
            raw = sheets[sheet]
            st.session_state.selected_sheet = sheet
            st.session_state.source_mode = "single"
        else:
            raw = pd.concat([df.assign(_Source_Sheet=name) for name, df in sheets.items()], ignore_index=True, sort=False)
            st.session_state.selected_sheet = "Combined worksheets"
            st.session_state.source_mode = "combined"
    else:
        raw = next(iter(sheets.values()))
    st.session_state.raw_df = raw
    if raw.empty:
        st.error("The selected worksheet is empty.")
    else:
        st.markdown(f"**{len(raw):,} rows · {len(raw.columns):,} columns · {st.session_state.selected_sheet}**")
        with st.expander("Preview source data", expanded=True):
            st.dataframe(raw.head(12), use_container_width=True, hide_index=True)
        cols = list(raw.columns)
        none = "— Not mapped —"
        opts = [none] + cols
        guess_date = detect_column(cols, ["invoice date", "bill date", "billing date", "date", "transaction date", "order date"])
        guess_rev = detect_column(cols, ["ex factory value", "sales value", "net sales", "revenue", "amount", "sales", "value", "basic value"])
        guess_qty = detect_column(cols, ["quantity", "qty", "units", "sales quantity"])
        guess_price = detect_column(cols, ["unit price", "price", "rate", "basic rate"])
        guess_cust = detect_column(cols, ["customer code", "customer id", "customer name", "party", "account", "debtor", "customer"])
        guess_prod = detect_column(cols, ["product code", "sku", "item code", "stock code", "product", "item", "material"])
        guess_inv = detect_column(cols, ["invoice no", "invoice number", "bill no", "bill number", "invoice", "document no"])
        guess_channel = detect_column(cols, ["channel", "sales channel", "distributor type", "business channel"])
        guess_category = detect_column(cols, ["product group", "category", "product category", "bucket", "division"])
        guess_region = detect_column(cols, ["region", "zone", "territory", "state", "location"])
        idx = lambda x: opts.index(x) if x in opts else 0
        with st.form("mapping_form"):
            st.markdown("### Map required fields")
            st.caption("Map the date and either a sales-value column or both quantity and unit price. Revenue should represent the value you want METRIX to analyse (for example, ex-factory sales value).")
            col1, col2, col3 = st.columns(3)
            with col1:
                date_col = st.selectbox("Transaction date *", opts, index=idx(guess_date))
            with col2:
                revenue_mode = st.radio("Sales value source", ["Use sales-value column", "Calculate quantity × unit price"], horizontal=False)
            with col3:
                dayfirst = st.checkbox("Dates are day-first (DD/MM/YYYY)", value=True)
            if revenue_mode == "Use sales-value column":
                revenue_col = st.selectbox("Sales / ex-factory value *", opts, index=idx(guess_rev))
                quantity_col = st.selectbox("Quantity (optional)", opts, index=idx(guess_qty))
                price_col = none
            else:
                col1, col2 = st.columns(2)
                with col1:
                    quantity_col = st.selectbox("Quantity *", opts, index=idx(guess_qty))
                with col2:
                    price_col = st.selectbox("Unit price *", opts, index=idx(guess_price))
                revenue_col = none
            st.markdown("### Map additional dimensions")
            d1, d2, d3 = st.columns(3)
            with d1:
                customer_col = st.selectbox("Customer / account", opts, index=idx(guess_cust))
                invoice_col = st.selectbox("Invoice / bill number", opts, index=idx(guess_inv))
            with d2:
                product_col = st.selectbox("Product / SKU", opts, index=idx(guess_prod))
                channel_col = st.selectbox("Channel", opts, index=idx(guess_channel))
            with d3:
                category_col = st.selectbox("Product category / bucket", opts, index=idx(guess_category))
                region_col = st.selectbox("Region / territory", opts, index=idx(guess_region))
            submitted = st.form_submit_button("Run METRIX analysis", use_container_width=True)
        if submitted:
            errors = []
            if date_col == none: errors.append("Map a transaction date.")
            if revenue_mode == "Use sales-value column" and revenue_col == none: errors.append("Map a sales-value column.")
            if revenue_mode == "Calculate quantity × unit price" and (quantity_col == none or price_col == none): errors.append("Map both quantity and unit price.")
            if errors:
                for err in errors: st.error(err)
            else:
                mapping = {
                    "date": date_col,
                    "revenue_mode": "field" if revenue_mode == "Use sales-value column" else "multiply",
                    "revenue": None if revenue_col == none else revenue_col,
                    "quantity": None if quantity_col == none else quantity_col,
                    "price": None if price_col == none else price_col,
                    "customer": None if customer_col == none else customer_col,
                    "product": None if product_col == none else product_col,
                    "invoice": None if invoice_col == none else invoice_col,
                    "channel": None if channel_col == none else channel_col,
                    "category": None if category_col == none else category_col,
                    "region": None if region_col == none else region_col,
                }
                try:
                    result = analyze_data(raw, mapping, dayfirst, st.session_state.warning_days, st.session_state.inactive_days)
                    st.session_state.mapping = mapping
                    st.session_state.dayfirst = dayfirst
                    st.session_state.analysis = result
                    st.session_state.report_text = build_report(result, st.session_state.source_name, st.session_state.currency)
                    st.success("METRIX analysis completed. Open Executive Overview or Management Report.")
                except Exception as exc:
                    st.error(f"Analysis could not be completed: {exc}")

elif analysis is None:
    hero("Your data is loaded. One setup step remains.", "Open Data Setup to select the worksheet, map the sales fields and run the analysis.", "READY FOR CONFIGURATION")
    st.info("No analysis has been run for the current source yet.")
    if st.button("Open Data Setup"):
        st.session_state["_force_setup"] = True
        st.rerun()

elif page == "Overview":
    a = analysis
    hero("The commercial picture, at a glance.", "A decision-oriented overview of the selected sales period, including concentration, customer activity, portfolio mix and comparable-period movement.", "EXECUTIVE OVERVIEW")
    st.markdown("")
    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("Sales value", fmt_money(a["total_revenue"]))
    m2.metric("Invoices", f"{a['invoice_count']:,}")
    m3.metric("Customers", f"{a['customer_count']:,}")
    m4.metric("Products", f"{a['product_count']:,}")
    m5.metric("Sales rows", f"{a['quality']['sales_rows']:,}")
    st.markdown(f"<div class='muted-note' style='margin:8px 0 20px'>Reporting window: {a['earliest_date']:%d %b %Y} — {a['latest_date']:%d %b %Y} · Reference date for account activity: {a['reference_date']:%d %b %Y}</div>", unsafe_allow_html=True)
    left, right = st.columns([1.55, 1])
    with left:
        section("01 / SALES MOMENTUM", "Monthly sales movement", "Monthly positive sales value; the last month may be partial when the source ends mid-month.")
        fig = px.area(a["monthly"], x="Month", y="Revenue", markers=True)
        fig.update_traces(line_color=BLUE, fillcolor="rgba(59,130,246,.12)", marker=dict(size=6))
        fig.update_layout(height=320, margin=dict(l=5, r=5, t=15, b=5), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="white", font_color=INK, xaxis_title=None, yaxis_title="Sales value", hovermode="x unified")
        fig.update_xaxes(showgrid=False)
        fig.update_yaxes(gridcolor="#EAF0F7", zeroline=False)
        st.plotly_chart(fig, use_container_width=True)
    with right:
        section("02 / ACCOUNT BASE", "Customer concentration", "Share of total sales contributed by the largest accounts.")
        vals = [a["top5_share"], max(0, a["top10_share"] - a["top5_share"]), max(0, 100 - a["top10_share"])]
        fig2 = go.Figure(go.Pie(labels=["Top 5", "Customers 6–10", "All others"], values=vals, hole=.68, marker=dict(colors=[BLUE, CYAN, "#DCE5F0"]), textinfo="none", hovertemplate="%{label}: %{value:.1f}%<extra></extra>"))
        fig2.add_annotation(text=f"{a['top5_share']:.1f}%<br><span style='font-size:10px'>TOP 5</span>", x=.5, y=.5, showarrow=False, font=dict(size=20, color=NAVY))
        fig2.update_layout(height=320, margin=dict(l=5, r=5, t=15, b=5), showlegend=True, legend=dict(orientation="h", y=-.08), paper_bgcolor="rgba(0,0,0,0)", font_color=INK)
        st.plotly_chart(fig2, use_container_width=True)
    if a["has_comparison"]:
        direction = "up" if a["growth_3m"] > 0 else "down" if a["growth_3m"] < 0 else "flat"
        kind = "positive" if direction == "up" else "warning" if direction == "down" else "normal"
        insight("Comparable 3-month movement", f"Sales were {fmt_pct(abs(a['growth_3m']))} {direction} across the latest complete 3-month period versus the preceding complete 3-month period. Recent: {fmt_money(a['recent_total'])}; previous: {fmt_money(a['previous_total'])}.", kind)
    else:
        insight("Comparable-period trend not available", "METRIX needs six complete calendar months to calculate a like-for-like 3-month comparison. The report does not substitute a partial-month comparison.", "warning")
    c1, c2, c3 = st.columns(3)
    with c1:
        inactive = int((a["customers"]["Status"] == "Inactive").sum()) if not a["customers"].empty else 0
        insight("Customer inactivity", f"{inactive:,} accounts are beyond the configured {a['inactive_days']}-day inactivity threshold. Review account cadence before treating them as lost.", "warning" if inactive else "positive")
    with c2:
        insight("Sales concentration", f"Top 5 accounts contribute {a['top5_share']:.1f}% of sales. This is a concentration signal, not a credit-risk measure.", "warning" if a['top5_share'] >= 50 else "normal")
    with c3:
        insight("Source quality", f"{a['quality']['exception_rows']:,} of {a['quality']['raw_rows']:,} source rows are excluded from positive-sales analysis and listed in Data Quality.", "warning" if a['quality']['exception_rows'] else "positive")
    section("03 / HIGHEST CONTRIBUTION", "Top customers and products")
    l, r = st.columns(2)
    with l:
        st.markdown("**Largest customers**")
        render_table(a["customers"][["Customer", "Revenue", "Revenue_Share_%", "Invoices", "Status"]], ["Revenue"], ["Revenue_Share_%"], 8)
    with r:
        st.markdown("**Leading products**")
        render_table(a["products"][["Product", "Revenue", "Revenue_Share_%", "Units", "ABC_Class"]], ["Revenue"], ["Revenue_Share_%"], 8)

elif page == "Customers":
    a = analysis
    hero("Know which accounts are carrying the business.", "Understand customer contribution, buying cadence, recency and comparable-period movement. Use the watchlist as a review queue, not an automatic churn verdict.", "CUSTOMER INTELLIGENCE")
    cust = a["customers"].copy()
    if cust.empty or (cust["Customer"] == "Unspecified").all():
        st.warning("Map a customer identifier in Data Setup to unlock account-level analysis.")
    else:
        active, watch, inactive = st.columns(3)
        active.metric("Active", f"{(cust['Status'] == 'Active').sum():,}")
        watch.metric("Watchlist", f"{(cust['Status'] == 'Watchlist').sum():,}")
        inactive.metric("Inactive", f"{(cust['Status'] == 'Inactive').sum():,}")
        st.caption(f"Reference date: {a['reference_date']:%d %b %Y}. Watchlist begins at {a['warning_days']} days; inactive begins at {a['inactive_days']} days since last purchase.")
        tab1, tab2, tab3 = st.tabs(["Account portfolio", "Activity watchlist", "Revenue movement"])
        with tab1:
            status_filter = st.multiselect("Filter account status", ["Active", "Watchlist", "Inactive"], default=["Active", "Watchlist", "Inactive"])
            view = cust[cust["Status"].isin(status_filter)]
            render_table(view[["Customer", "Revenue", "Revenue_Share_%", "Invoices", "Active_Months", "Days_Inactive", "Avg_Invoice_Value", "Status"]], ["Revenue", "Avg_Invoice_Value"], ["Revenue_Share_%"], 500)
            fig = px.bar(cust.head(15).sort_values("Revenue"), x="Revenue", y="Customer", orientation="h", color="Status", color_discrete_map={"Active": MINT, "Watchlist": AMBER, "Inactive": RED})
            fig.update_layout(height=430, margin=dict(l=5, r=5, t=15, b=5), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="white", xaxis_title="Sales value", yaxis_title=None, legend_title=None)
            st.plotly_chart(fig, use_container_width=True)
        with tab2:
            watchlist = cust[cust["Status"].isin(["Watchlist", "Inactive"])].sort_values(["Status", "Revenue"], ascending=[False, False])
            st.markdown("**Accounts requiring a sales-owner review**")
            render_table(watchlist[["Customer", "Revenue", "Last_Purchase", "Days_Inactive", "Invoices", "Active_Months", "Status"]], ["Revenue"], [], 500)
            st.caption("Historical sales shown above are not forecast lost revenue. Validate seasonality, project cycles and account ownership before taking action.")
        with tab3:
            if a["has_comparison"]:
                moved = cust[cust["Previous_3M_Revenue"] > 0].sort_values("Change_3M_%")
                render_table(moved[["Customer", "Previous_3M_Revenue", "Recent_3M_Revenue", "Change_3M_%"]], ["Previous_3M_Revenue", "Recent_3M_Revenue"], ["Change_3M_%"], 500)
            else:
                st.info("A customer-level comparable-period movement needs at least six complete months of data.")

elif page == "Products":
    a = analysis
    hero("See what is driving the product portfolio.", "Prioritise the products behind sales value, understand concentration and identify items whose recent comparable-period sales have weakened.", "PRODUCT INTELLIGENCE")
    prod = a["products"].copy()
    if prod.empty or (prod["Product"] == "Unspecified").all():
        st.warning("Map a product / SKU identifier in Data Setup to unlock product analysis.")
    else:
        x1, x2, x3 = st.columns(3)
        x1.metric("A-class products", f"{(prod['ABC_Class'] == 'A').sum():,}")
        x2.metric("B-class products", f"{(prod['ABC_Class'] == 'B').sum():,}")
        x3.metric("C-class products", f"{(prod['ABC_Class'] == 'C').sum():,}")
        l, r = st.columns([1.1, 1])
        with l:
            section("01 / PORTFOLIO", "Revenue concentration by product")
            fig = px.bar(prod.head(18).sort_values("Revenue"), x="Revenue", y="Product", orientation="h", color="ABC_Class", color_discrete_map={"A": BLUE, "B": CYAN, "C": "#B7C6D9"})
            fig.update_layout(height=490, margin=dict(l=5, r=5, t=10, b=5), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="white", xaxis_title="Sales value", yaxis_title=None, legend_title="ABC class")
            st.plotly_chart(fig, use_container_width=True)
        with r:
            section("02 / MIX", "ABC portfolio split")
            abc = prod.groupby("ABC_Class", as_index=False).agg(Products=("Product", "count"), Revenue=("Revenue", "sum"))
            fig2 = px.pie(abc, names="ABC_Class", values="Revenue", hole=.64, color="ABC_Class", color_discrete_map={"A": BLUE, "B": CYAN, "C": "#B7C6D9"})
            fig2.update_layout(height=300, margin=dict(l=5, r=5, t=10, b=5), paper_bgcolor="rgba(0,0,0,0)", legend_title="Class")
            st.plotly_chart(fig2, use_container_width=True)
            st.markdown("<div class='soft-panel'><b>ABC method</b><div class='muted-note' style='margin-top:5px'>Products are ranked by sales value. A covers the first 80% cumulative sales value, B the next 15%, and C the remainder. This is not a margin or profitability classification.</div></div>", unsafe_allow_html=True)
        section("03 / PRODUCT DETAIL", "Portfolio schedule")
        render_table(prod[["Product", "Revenue", "Revenue_Share_%", "Units", "Avg_Selling_Value", "Invoices", "Customers", "ABC_Class", "Change_3M_%"]], ["Revenue", "Avg_Selling_Value"], ["Revenue_Share_%", "Change_3M_%"], 500)
        if a["has_comparison"]:
            declined = prod[(prod["Previous_3M_Revenue"] > 0) & (prod["Change_3M_%"] <= -30)].sort_values("Previous_3M_Revenue", ascending=False)
            if not declined.empty:
                insight("Products to review", f"{len(declined):,} products show a 30% or greater fall in the comparable 3-month window. Check stock availability, discontinuation, pricing and customer demand before interpreting this as lost demand.", "warning")

elif page == "Channels & Regions":
    a = analysis
    hero("Understand where sales are coming from.", "Compare channel, category and regional contribution using the dimensions available in your source workbook.", "CHANNEL & REGION INTELLIGENCE")
    sections = [("Channel", a["channel"]), ("Category", a["category"]), ("Region", a["region"])]
    available = [(name, df) for name, df in sections if not df.empty]
    if not available:
        st.warning("Map Channel, Product Category and/or Region in Data Setup to enable these views.")
    else:
        tabs = st.tabs([name for name, _ in available])
        for tab, (name, df) in zip(tabs, available):
            with tab:
                left, right = st.columns([1.2, 1])
                with left:
                    fig = px.bar(df.head(20).sort_values("Revenue"), x="Revenue", y=df.columns[0], orientation="h", color="Revenue_Share_%", color_continuous_scale=["#BEEAF0", BLUE])
                    fig.update_layout(height=440, margin=dict(l=5, r=5, t=12, b=5), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="white", xaxis_title="Sales value", yaxis_title=None, coloraxis_showscale=False)
                    st.plotly_chart(fig, use_container_width=True)
                with right:
                    st.markdown(f"**{name} contribution**")
                    render_table(df, ["Revenue"], ["Revenue_Share_%", "Change_3M_%"] if "Change_3M_%" in df.columns else ["Revenue_Share_%"], 100)
                if "Change_3M_%" in df.columns:
                    downs = df[(df["Previous_3M_Revenue"] > 0) & (df["Change_3M_%"] < 0)]
                    if not downs.empty:
                        insight(f"Declining {name.lower()} segments", f"{len(downs):,} {name.lower()} segments declined in the comparable 3-month window. Check whether the movement is concentrated in one large account or spread across the segment.", "warning")

elif page == "Management Report":
    a = analysis
    hero("A written view for the management meeting.", "METRIX turns the analysis into findings, commercial implications, suggested actions and explicit limitations. The report is generated from the current dataset and settings.", "MANAGEMENT REPORT")
    report = build_report(a, st.session_state.source_name, st.session_state.currency)
    st.session_state.report_text = report
    html_report = build_html_report(report, st.session_state.source_name)
    x, y, z = st.columns([1, 1, 2])
    with x:
        st.download_button("Download report (.txt)", report.encode("utf-8"), file_name="METRIX_Management_Report.txt", mime="text/plain", use_container_width=True)
    with y:
        st.download_button("Download styled report (.html)", html_report.encode("utf-8"), file_name="METRIX_Management_Report.html", mime="text/html", use_container_width=True)
    with z:
        st.caption("The HTML report can be opened in a browser and printed to PDF. Review the definitions and caveats before circulating it.")
    st.markdown(
        f"<div class='report-sheet'><div class='small-label'>METRIX / MANAGEMENT INTELLIGENCE</div>"
        f"<h3 style='margin:8px 0 0'>Executive and commercial analysis</h3>"
        f"<pre class='report-pre'>{html.escape(report)}</pre></div>",
        unsafe_allow_html=True,
    )

elif page == "Rule Studio":
    a = analysis
    hero("Model a commercial rule without hard-coding policy.", "Use this sandbox to test a simple threshold-based sales incentive scenario. It is deliberately separate from the management report and does not claim to reproduce an approved RAK or company scheme.", "RULE STUDIO")
    st.warning("Illustrative scenario only. Do not use this output for payroll, distributor settlement or official incentive payout. Enter the currently approved policy yourself and validate it with the business owner.")
    dimensions = [("Customer", "Customer"), ("Channel", "Channel"), ("Category", "Category"), ("Region", "Region")]
    available = [label for label, col in dimensions if col in a["sales"].columns and a["sales"][col].nunique() > 1 and not (a["sales"][col] == "Unspecified").all()]
    if not available:
        st.info("Map at least one grouping field (Customer, Channel, Category or Region) in Data Setup.")
    else:
        c1, c2, c3 = st.columns(3)
        with c1:
            grouping = st.selectbox("Evaluate by", available)
        with c2:
            threshold = st.number_input("Qualifying sales threshold", min_value=0.0, value=1_000_000.0, step=100_000.0)
        with c3:
            rate = st.number_input("Reward rate (%)", min_value=0.0, max_value=100.0, value=1.5, step=.25)
        basis = st.radio("Reward basis", ["All sales once threshold is met", "Only sales above threshold"], horizontal=True)
        grouped = a["sales"].groupby(grouping, as_index=False).agg(Sales=("Revenue", "sum"), Invoices=("Invoice", "nunique"), Customers=("Customer", "nunique"))
        grouped["Qualified"] = grouped["Sales"] >= threshold
        eligible = grouped["Sales"] if basis.startswith("All sales") else (grouped["Sales"] - threshold).clip(lower=0)
        grouped["Illustrative_Reward"] = np.where(grouped["Qualified"], eligible * rate / 100, 0)
        st.metric("Illustrative total reward", fmt_money(grouped["Illustrative_Reward"].sum()))
        render_table(grouped.sort_values("Sales", ascending=False), ["Sales", "Illustrative_Reward"], [], 500)
        st.caption("This sandbox applies one threshold and one rate to the selected grouping over the entire analysed period. It does not support multi-period target attainment, eligibility exclusions, caps, clawbacks, product rules or approval workflows.")

elif page == "Data Quality & Export":
    a = analysis
    hero("Check the inputs. Take the outputs with you.", "Review the records excluded from positive-sales analysis, understand how the dataset was interpreted, and export the analysis schedules.", "DATA QUALITY & EXPORT")
    q = a["quality"]
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Raw rows", f"{q['raw_rows']:,}")
    k2.metric("Included rows", f"{q['sales_rows']:,}")
    k3.metric("Excluded rows", f"{q['exception_rows']:,}")
    k4.metric("Included share", f"{q['sales_row_share']:.1f}%")
    section("01 / EXCLUSION SUMMARY", "What METRIX did not include")
    if q["exception_counts"]:
        exc_df = pd.DataFrame([{"Reason": k, "Rows": v} for k, v in q["exception_counts"].items()]).sort_values("Rows", ascending=False)
        fig = px.bar(exc_df.sort_values("Rows"), x="Rows", y="Reason", orientation="h", color="Rows", color_continuous_scale=["#BEEAF0", BLUE])
        fig.update_layout(height=300, margin=dict(l=5, r=5, t=10, b=5), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="white", coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.success("No excluded rows were identified by the configured validation rules.")
    st.markdown("**Excluded record detail**")
    render_table(a["exceptions"][[c for c in ["Source_Row", "Date", "Invoice", "Customer", "Product", "Quantity", "Revenue", "Record_Status"] if c in a["exceptions"].columns]], ["Revenue"], [], 500)
    st.caption("Excluded records remain available here for reconciliation. The main business metrics use included positive sales only.")
    section("02 / EXPORTS", "Download analysis outputs")
    col1, col2 = st.columns(2)
    with col1:
        st.download_button("Download analysis workbook (.xlsx)", build_excel_export(a), file_name="METRIX_Analysis_Export.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
    with col2:
        report = build_report(a, st.session_state.source_name, st.session_state.currency)
        st.download_button("Download management report (.txt)", report.encode("utf-8"), file_name="METRIX_Management_Report.txt", mime="text/plain", use_container_width=True)
    with st.expander("Methodology and controls"):
        st.markdown("""
        - The selected date column is parsed using the configured day-first setting.
        - Sales value is taken from the selected amount column or calculated as quantity × unit price.
        - Cancellation invoices are excluded when the invoice identifier begins with `C` (case-insensitive).
        - Negative sales values, negative quantities, zero sales values, non-positive quantities and invalid dates/amounts are excluded from the main positive-sales analysis.
        - Customer and product concentration are based on recorded positive sales value.
        - Customer activity is measured from the latest included transaction in this dataset.
        - Comparable 3-month growth uses complete calendar months only and requires six complete months.
        - Exclusions and assumptions are visible in the report; this is not a statutory financial statement or a source-system reconciliation.
        """)

