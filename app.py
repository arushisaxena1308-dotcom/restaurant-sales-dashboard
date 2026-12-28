import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

st.set_page_config(
    page_title="Restaurant Sales Dashboard", page_icon="🍽️", layout="wide"
)

st.title("🍽️ Restaurant Sales & Tipping Dashboard")
st.write(
    "Interactive data analytics dashboard built with Python, Pandas,"
    " Matplotlib, and Streamlit."
)


@st.cache_data
def load_data():
  try:
    return sns.load_dataset("tips")
  except Exception:
    url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
    return pd.read_csv(url)


df = load_data()

# Sidebar Filters
st.sidebar.header("Filter Data")
selected_time = st.sidebar.multiselect(
    "Select Time (Lunch / Dinner):",
    options=df["time"].unique(),
    default=df["time"].unique(),
)
selected_days = st.sidebar.multiselect(
    "Select Days:",
    options=df["day"].unique(),
    default=df["day"].unique(),
)

filtered_df = df[
    (df["time"].isin(selected_time)) & (df["day"].isin(selected_days))
]

# KPI Cards
col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"${filtered_df['total_bill'].sum():,.2f}")
col2.metric("Total Bills", len(filtered_df))
col3.metric("Average Tip", f"${filtered_df['tip'].mean():.2f}")

st.divider()

# Side-by-side Charts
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

with st.expander("View Raw Data Table"):
  st.dataframe(filtered_df)