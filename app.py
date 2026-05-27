
import streamlit as st
import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("retail_sales_dataset.csv")
df['Date'] = pd.to_datetime(df['Date'])

# Sidebar Filters
st.sidebar.header("Filters")
category = st.sidebar.multiselect("Product Category", options=df['Product Category'].unique(), default=df['Product Category'].unique())
gender = st.sidebar.multiselect("Gender", options=df['Gender'].unique(), default=df['Gender'].unique())
date_range = st.sidebar.date_input("Date Range", [df['Date'].min(), df['Date'].max()])

# Filter Data
filtered_df = df[
    (df['Product Category'].isin(category)) &
    (df['Gender'].isin(gender)) &
    (df['Date'] >= pd.to_datetime(date_range[0])) &
    (df['Date'] <= pd.to_datetime(date_range[1]))
]

# Main Title
st.title("📊 Retail Sales Data Dashboard")

# KPIs
st.metric("Total Revenue", f"₹{filtered_df['Total Amount'].sum():,.0f}")
st.metric("Total Transactions", len(filtered_df))
st.metric("Total Units Sold", filtered_df['Quantity'].sum())

# Charts
st.subheader("🗓️ Sales Over Time")
fig1 = px.line(filtered_df.groupby('Date').sum(numeric_only=True).reset_index(), x='Date', y='Total Amount', title="Daily Revenue")
st.plotly_chart(fig1, use_container_width=True)

st.subheader("📦 Sales by Product Category")
fig2 = px.bar(filtered_df.groupby('Product Category').sum(numeric_only=True).reset_index(), x='Product Category', y='Total Amount', color='Product Category')
st.plotly_chart(fig2, use_container_width=True)

st.subheader("🧍 Gender-wise Purchase Distribution")
fig3 = px.pie(filtered_df, names='Gender', values='Total Amount', title="Revenue by Gender")
st.plotly_chart(fig3, use_container_width=True)

st.subheader("📥 Download Filtered Data")
st.download_button("Download CSV", filtered_df.to_csv(index=False), "filtered_sales_data.csv", "text/csv")
