import streamlit as st
import pandas as pd

st.set_page_config(page_title="BazaarLens Dashboard", layout="wide")
st.title("BazaarLens — Indian E-Commerce Analytics")
st.write("ShopIN synthetic Indian e-commerce dataset (Jan 2023 – Dec 2024)")

# data load karo
orders = pd.read_csv('data/orders.csv')
items = pd.read_csv('data/order_items.csv')
payments = pd.read_csv('data/payments.csv')
products = pd.read_csv('data/products.csv')
customers = pd.read_csv('data/customers.csv')
returns = pd.read_csv('data/returns.csv')

orders['order_purchase_timestamp'] = pd.to_datetime(orders['order_purchase_timestamp'])
delivered = orders[orders['order_status'] == 'delivered']
df = delivered.merge(items, on='order_id', how='left')
df = df.merge(products[['product_id', 'product_category_name']], on='product_id', how='left')
df = df.merge(payments[['order_id', 'payment_method', 'payment_value']], on='order_id', how='left')
df = df.merge(customers[['customer_id', 'customer_city', 'customer_state']], on='customer_id', how='left')

# KPIs
total_sales = df['price'].sum()
total_orders = df['order_id'].nunique()
total_customers = df['customer_id'].nunique()
return_rate = len(returns) / len(items) * 100

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"Rs {total_sales:,.0f}")
col2.metric("Delivered Orders", total_orders)
col3.metric("Customers", total_customers)
col4.metric("Return Rate", f"{return_rate:.2f}%")

# monthly sales
st.subheader("Monthly Sales Trend")
df['order_month'] = df['order_purchase_timestamp'].dt.to_period('M')
monthly = df.groupby('order_month')['price'].sum()
st.bar_chart(monthly)

# top categories
st.subheader("Top 10 Categories by Sales")
top_cat = df.groupby('product_category_name')['price'].sum().sort_values(ascending=False).head(10)
st.bar_chart(top_cat)

# payment methods
st.subheader("Payment Methods (Orders)")
pay_df = delivered[['order_id']].merge(payments, on='order_id', how='left')
st.bar_chart(pay_df['payment_method'].value_counts())

# return rate by category
st.subheader("Return Rate by Category (%)")
ret = returns.merge(products[['product_id', 'product_category_name']], on='product_id', how='left')
cat_total = df.groupby('product_category_name').size()
cat_ret = ret.groupby('product_category_name').size()
ret_rate = (cat_ret / cat_total * 100).sort_values(ascending=False)
st.bar_chart(ret_rate)