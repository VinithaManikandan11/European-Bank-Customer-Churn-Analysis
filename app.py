
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('/content/European_Bank(1).csv')

st.title("European Bank Customer Churn Analysis")

st.write("Customer Churn Analysis Dashboard")

total_customers = len(df)

churned_customers = (df['Exited'] == 1).sum()

retained_customers = (df['Exited'] == 0).sum()

churn_rate = df['Exited'].mean() * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", total_customers)

col2.metric("Churned Customers", churned_customers)

col3.metric("Retained Customers", retained_customers)

col4.metric("Churn Rate", f"{churn_rate:.2f}%")

st.subheader("Customer Distribution by Geography")

geo_count = df['Geography'].value_counts()

st.bar_chart(geo_count)

st.subheader("Customer Distribution by Gender")

gender_count = df['Gender'].value_counts()

st.bar_chart(gender_count)

st.subheader("Customer Churn Analysis")

churn_count = df['Exited'].value_counts()

st.bar_chart(churn_count)

st.subheader("Customer Age Distribution")

fig, ax = plt.subplots()

sns.histplot(df['Age'], bins=30, ax=ax)

st.pyplot(fig)

st.success("Dashboard Created Successfully!")
