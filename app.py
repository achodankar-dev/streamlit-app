import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Liquor Explorer", layout="wide")
st.title("🍷 Liquor Store Explorer")

# ── Load & clean data ──────────────────────────────
df = pd.read_csv("bcl-data.csv", dtype={"PRODUCT_BASE_UPC_NO": str})
df = df.dropna(subset=["PRODUCT_PRICE", "PRODUCT_ALCOHOL_PERCENT"])

# ── Sidebar filters ────────────────────────────────
st.sidebar.header("Filters")

country = st.sidebar.selectbox(
    "Country",
    sorted(df["PRODUCT_COUNTRY_ORIGIN_NAME"].dropna().unique())
)

category = st.sidebar.multiselect(
    "Category",
    sorted(df["ITEM_CATEGORY_NAME"].dropna().unique()),
    default=df["ITEM_CATEGORY_NAME"].unique().tolist()
)

price_range = st.sidebar.slider(
    "Price Range",
    float(df["PRODUCT_PRICE"].min()),
    float(df["PRODUCT_PRICE"].max()),
    (float(df["PRODUCT_PRICE"].min()), float(df["PRODUCT_PRICE"].max()))
)

alcohol_range = st.sidebar.slider(
    "Alcohol %",
    float(df["PRODUCT_ALCOHOL_PERCENT"].min()),
    float(df["PRODUCT_ALCOHOL_PERCENT"].max()),
    (float(df["PRODUCT_ALCOHOL_PERCENT"].min()), float(df["PRODUCT_ALCOHOL_PERCENT"].max()))
)

# ── Apply filters ──────────────────────────────────
filtered_df = df[
    (df["PRODUCT_COUNTRY_ORIGIN_NAME"] == country) &
    (df["ITEM_CATEGORY_NAME"].isin(category)) &
    (df["PRODUCT_PRICE"].between(price_range[0], price_range[1])) &
    (df["PRODUCT_ALCOHOL_PERCENT"].between(alcohol_range[0], alcohol_range[1]))
]

# ── Summary ────────────────────────────────────────
st.subheader(f"🔍 Found {len(filtered_df)} products")

# ── Tabbed display ─────────────────────────────────
tab1, tab2 = st.tabs(["📊 Data", "📈 Distribution"])

with tab1:
    st.dataframe(filtered_df)

with tab2:
    if len(filtered_df) > 0:
        fig, ax = plt.subplots()
        ax.hist(filtered_df["PRODUCT_ALCOHOL_PERCENT"], bins=20)
        st.pyplot(fig)
    else:
        st.warning("No data available")

# ── Download ───────────────────────────────────────
csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download Filtered Data",
    csv,
    "filtered_products.csv",
    "text/csv"
)