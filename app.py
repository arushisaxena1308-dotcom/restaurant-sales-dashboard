import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

st.set_page_config(
    page_title="Restaurant Sales Dashboard", page_icon="🍽️", layout="wide"
)

st.title("🍽️ Restaurant Sales & Tipping Dashboard")
st.write(
    "Upload your **CSV file** from the sidebar (or explore the default sample"
    " dataset) to instantly view charts and summary metrics."
)

# --- FILE UPLOAD OPTION ---
uploaded_file = st.sidebar.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
  df = pd.read_csv(uploaded_file)
  st.sidebar.success("Custom CSV loaded!")
else:
  st.sidebar.info("Using default sample dataset (tips).")

  @st.cache_data
  def load_default_data():
    try:
      return sns.load_dataset("tips")
    except Exception:
      url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
      return pd.read_csv(url)

  df = load_default_data()

# --- CHECK IF COLUMNS MATCH DEFAULT RESTAURANT DATA ---
required_cols = {"day", "time", "total_bill", "tip"}

if required_cols.issubset(df.columns):
  # Restaurant Dashboard Mode
  st.sidebar.header("Filter Data")
  selected_time = st.sidebar.multiselect(
      "Select Time (Lunch / Dinner):",
      options=df["time"].dropna().unique(),
      default=df["time"].dropna().unique(),
  )
  selected_days = st.sidebar.multiselect(
      "Select Days:",
      options=df["day"].dropna().unique(),
      default=df["day"].dropna().unique(),
  )

  filtered_df = df[
      (df["time"].isin(selected_time)) & (df["day"].isin(selected_days))
  ]

  col1, col2, col3 = st.columns(3)
  col1.metric("Total Revenue", f"${filtered_df['total_bill'].sum():,.2f}")
  col2.metric("Total Bills", len(filtered_df))
  col3.metric("Average Tip", f"${filtered_df['tip'].mean():.2f}")

  st.divider()

  c1, c2 = st.columns(2)
  with c1:
    st.subheader("Total Sales by Day")
    day_sales = filtered_df.groupby("day", observed=False)["total_bill"].sum()
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    day_sales.plot(kind="bar", ax=ax1, color="teal")
    ax1.set_ylabel("Total Bill ($)")
    ax1.tick_params(axis="x", rotation=0)
    st.pyplot(fig1)

  with c2:
    st.subheader("Average Tip: Lunch vs Dinner")
    time_tips = filtered_df.groupby("time", observed=False)["tip"].mean()
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    time_tips.plot(kind="bar", ax=ax2, color="coral")
    ax2.set_ylabel("Average Tip ($)")
    ax2.tick_params(axis="x", rotation=0)
    st.pyplot(fig2)

else:
  # --- SMART AUTO-MODE FOR ANY OTHER CSV ---
  st.info(
      "Custom CSV detected! Choose columns below to generate your own chart."
  )
  num_cols = df.select_dtypes(include="number").columns.tolist()
  cat_cols = df.select_dtypes(exclude="number").columns.tolist()

  col1, col2 = st.columns(2)
  col1.metric("Total Rows", df.shape[0])
  col2.metric("Total Columns", df.shape[1])

  st.divider()

  if num_cols and cat_cols:
    c1, c2 = st.columns(2)
    with c1:
      group_col = st.selectbox("Group by (Category):", cat_cols)
    with c2:
      value_col = st.selectbox("Calculate (Number):", num_cols)

    agg_type = st.radio(
        "Metric:", ["Total (Sum)", "Average (Mean)"], horizontal=True
    )
    if agg_type == "Total (Sum)":
      grouped = df.groupby(group_col)[value_col].sum()
    else:
      grouped = df.groupby(group_col)[value_col].mean()

    fig, ax = plt.subplots(figsize=(8, 4))
    grouped.plot(kind="bar", ax=ax, color="teal")
    ax.set_title(f"{agg_type} of {value_col} by {group_col}")
    ax.set_ylabel(value_col)
    ax.tick_params(axis="x", rotation=45)
    st.pyplot(fig)
  else:
    st.warning(
        "Need at least one text/category column and one number column to draw a"
        " bar chart."
    )

with st.expander("View Raw Data Table"):
  st.dataframe(df if not required_cols.issubset(df.columns) else filtered_df)
