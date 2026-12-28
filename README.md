# restaurant-sales-dashboard
Interactive restaurant sales &amp; tipping dashboard built with Python, Pandas, Matplotlib, and Streamlit.
# 🍽️ Restaurant Sales & Tipping Dashboard

An interactive data analytics web app built with **Python, Pandas, Seaborn, Matplotlib, and Streamlit** to analyze restaurant sales, peak revenue days, and tipping behavior.

## 🔗 Live Demo
👉 [Open Live Dashboard](https://restaurant-sales-dashboard1.streamlit.app/)

## 📊 Features
- **Interactive Filters:** Filter data by meal time (**Lunch / Dinner**) and **Day of the week** from the sidebar.
- **KPI Summary Cards:** Real-time calculation of **Total Revenue**, **Total Bills**, and **Average Tip**.
- **Visualizations:** Side-by-side bar charts showing total sales by day and average tip comparison between Lunch and Dinner.
- **Raw Data Viewer:** Expandable table to inspect the filtered dataset directly inside the app.

## 💡 Key Insights
1. **Weekend Revenue Peak:** Saturday and Sunday generate the highest total sales, while Friday is the slowest day.
2. **Higher Dinner Tips:** Customers tip higher on average during **Dinner** compared to **Lunch**.

## 📁 Sample Data File
A 7-day test dataset (`test_7days.csv`) covering Monday through Sunday is included in this repository so you can easily download and test the custom CSV upload feature.

## 🛠️ Tech Stack
- **Python**
- **Pandas** (data cleaning, filtering, `groupby` aggregation)
- **Seaborn** (sample `tips` dataset)
- **Matplotlib** (bar charts)
- **Streamlit** (interactive web app & deployment)
