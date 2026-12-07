# BazaarLens — Indian E-Commerce Analytics

Sales, returns & customer behaviour analysis on the ShopIN synthetic Indian e-commerce dataset.

## Dataset
- **Source:** [ShopIN — Synthetic Indian E-Commerce Dataset](https://www.kaggle.com/datasets/josephbenofficial/shopin) (Kaggle, CC0 — public domain)
- **Note:** This is a *synthetic* dataset — the orders are simulated, not real. It is used here to practise end-to-end analytics on realistic Indian e-commerce patterns.
- **Scale:** 16,091 orders, 6,000 customers, 1,500 products, 25 categories (Jan 2023 – Dec 2024)
- **Tables:** orders, order_items, payments, products, customers, sellers, returns

## Tech Stack
Python • pandas • matplotlib • seaborn • Jupyter Notebook • Streamlit • SQL

## Project Structure
bazaarlens/
├── data/ # ShopIN CSV files
├── notebooks/
│ └── 01-eda.ipynb # Full analysis
├── charts/ # Saved charts
├── sql/ # SQL queries
├── dashboard/
│ └── app.py # Streamlit dashboard
└── README.md



## Key Findings
1. **Festive-season spike:** Sales jump ~3x in Oct–Nov. Peak month Nov 2024 at ~₹3.06 crore vs ~₹70 lakh–₹1 crore in normal months.
2. **High-value categories drive revenue:** Laptops ~₹7.2 crore, Jewellery ~₹4.4 crore, Mobiles ~₹3.7 crore.
3. **UPI dominates payments:** 6,163 orders (44%), ~₹10.5 crore. EMI is 2nd by value (~₹7.7 crore from only 1,519 orders) — EMI buyers purchase high-ticket items.
4. **Returns are a fashion problem:** Overall return rate 7.57% (1,891 returns), but Fashion Women 28%, Fashion Men 27%, Footwear 23.5%. Top reason: Size issue (641, 34%), followed by Defective (498, 26%).
5. **Strong repeat behaviour:** 56% of customers (3,167 of 5,696) ordered more than once.
6. **Metro concentration:** Top cities Delhi, Mumbai, Bengaluru, Hyderabad; top states Maharashtra, Karnataka, Delhi.

## Charts
![Monthly Sales](charts/monthly_sales.png)
![Top Categories](charts/top_categories.png)
![Payment Methods](charts/payment_methods.png)
![Return Rate](charts/return_rate.png)
![Return Reasons](charts/return_reasons.png)
![Top States](charts/top10_states.png)