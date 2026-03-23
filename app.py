import streamlit as st
import pandas as pd
import sqlite3

# Title
st.title(" Restaurant Data Analysis Dashboard")
# Database connecting
conn = sqlite3.connect("restaurants.db")
# Loading the datasets
restaurants = pd.read_csv("cleaned_data.csv")
orders = pd.read_json("orders.json")
# Create tables
restaurants.to_sql("restaurants", conn, if_exists="replace", index=False)
orders.to_sql("orders", conn, if_exists="replace", index=False)
# Top Rated Restaurants
st.subheader(" Top Rated Restaurants")
top = pd.read_sql(" SELECT name, rate FROM restaurants ORDER BY rate DESC LIMIT 10 ", conn)
st.dataframe(top)
# Top Locations
st.subheader(" Top Locations")
loc = pd.read_sql("SELECT location, COUNT(*) AS total FROM restaurants GROUP BY location ORDER BY total DESC LIMIT 10", conn)
st.dataframe(loc)
# Total Orders
st.subheader("Total Orders")
total_orders = pd.read_sql(" SELECT COUNT(*) AS total_orders FROM orders ", conn)
st.dataframe(total_orders)
# Total Revenue
st.subheader("Total Revenue")
revenue = pd.read_sql(" SELECT SUM(order_value) AS total_revenue FROM orders", conn)
st.dataframe(revenue)
# Top Restaurants by Revenue
st.subheader("Top Revenue Restaurants")
top_rev = pd.read_sql(" SELECT restaurant_name, SUM(order_value) AS revenue FROM orders GROUP BY restaurant_name ORDER BY revenue DESC LIMIT 10", conn)

st.dataframe(top_rev)
# Payment Method Analysis
st.subheader("Payment Method Usage")

payment = pd.read_sql(" SELECT payment_method, COUNT(*) AS total FROM orders GROUP BY payment_method", conn)
st.dataframe(payment)

# oin Analysis
st.subheader(" Combined Data (Orders + Restaurants)")

join_data = pd.read_sql("SELECT r.name, r.rate, o.order_value FROM orders o JOIN restaurants r ON o.restaurant_name = r.name LIMIT 10", conn)
st.dataframe(join_data)
# Footer
st.write(" Project Completed using Pandas, SQL, and Streamlit")

#Answers for questions
st.header("Answers for Questions")

st.subheader("1️ Which Bangalore locations have the highest average restaurant ratings?")
q1 = pd.read_sql("SELECT location, AVG(rate) AS avg_rating FROM restaurants GROUP BY location ORDER BY avg_rating DESC LIMIT 10", conn)
st.dataframe(q1)

st.subheader("2️ Which locations are over-saturated with restaurants?")
q2 = pd.read_sql("SELECT location, COUNT(*) AS total_restaurants FROM restaurants GROUP BY location ORDER BY total_restaurants DESC LIMIT 10", conn)
st.dataframe(q2)

st.subheader("3️ Does online ordering improve restaurant ratings?")
q3 = pd.read_sql("SELECT online_order, AVG(rate) AS avg_rating FROM restaurants GROUP BY online_order", conn)
st.dataframe(q3)

st.subheader("4️ Does table booking correlate with higher ratings?")
q4 = pd.read_sql("SELECT book_table, AVG(rate) AS avg_rating FROM restaurants GROUP BY book_table", conn)
st.dataframe(q4)

st.subheader("5️ What price range delivers the best customer satisfaction?")
q5 = pd.read_sql("SELECT cost_for_two, AVG(rate) AS avg_rating FROM restaurants GROUP BY cost_for_two ORDER BY avg_rating DESC LIMIT 10", conn)
st.dataframe(q5)

st.subheader("6️ How do low, mid, and premium-priced restaurants perform?")
q6 = pd.read_sql("SELECT CASE WHEN cost_for_two < 500 THEN 'Low' WHEN cost_for_two BETWEEN 500 AND 1000 THEN 'Mid' ELSE 'Premium' END AS price_category, AVG(rate) AS avg_rating FROM restaurants GROUP BY price_category", conn)
st.dataframe(q6)

st.subheader("7️ Which cuisines are most common in Bangalore?")
q7 = pd.read_sql("SELECT cuisines, COUNT(*) AS total FROM restaurants GROUP BY cuisines ORDER BY total DESC LIMIT 10", conn)
st.dataframe(q7)

st.subheader("8️ Which cuisines receive the highest average ratings?")
q8 = pd.read_sql("SELECT cuisines, AVG(rate) AS avg_rating FROM restaurants GROUP BY cuisines ORDER BY avg_rating DESC LIMIT 10", conn)
st.dataframe(q8)

st.subheader("9️ Which cuisines perform well despite fewer restaurants?")
q9 = pd.read_sql("SELECT cuisines, COUNT(*) AS total, AVG(rate) AS avg_rating FROM restaurants GROUP BY cuisines HAVING total < 50 ORDER BY avg_rating DESC LIMIT 10", conn)
st.dataframe(q9)

st.subheader("10 What is the relationship between restaurant cost and rating?")
q10 = pd.read_sql("SELECT cost_for_two, AVG(rate) AS avg_rating FROM restaurants GROUP BY cost_for_two ORDER BY cost_for_two", conn)
st.dataframe(q10)