-- 1. Monthly sales trend
SELECT strftime('%Y-%m', order_purchase_timestamp) AS month,
       SUM(price) AS total_sales
FROM orders o
JOIN order_items i ON o.order_id = i.order_id
WHERE o.order_status = 'delivered'
GROUP BY month
ORDER BY month;

-- 2. Top 10 categories by sales
SELECT p.product_category_name,
       SUM(i.price) AS total_sales
FROM order_items i
JOIN products p ON i.product_id = p.product_id
JOIN orders o ON i.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY p.product_category_name
ORDER BY total_sales DESC
LIMIT 10;

-- 3. Payment method share
SELECT payment_method,
       COUNT(*) AS num_orders,
       SUM(payment_value) AS total_value
FROM payments
GROUP BY payment_method
ORDER BY total_value DESC;

-- 4. Return rate by category
SELECT p.product_category_name,
       COUNT(r.return_id) * 100.0 / COUNT(i.order_item_id) AS return_rate_pct
FROM orders o
JOIN order_items i ON o.order_id = i.order_id
JOIN products p ON i.product_id = p.product_id
LEFT JOIN returns r ON i.order_id = r.order_id AND i.product_id = r.product_id
WHERE o.order_status = 'delivered'
GROUP BY p.product_category_name
ORDER BY return_rate_pct DESC;

-- 5. Repeat customers
SELECT c.customer_unique_id,
       COUNT(DISTINCT o.order_id) AS num_orders
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_unique_id
HAVING num_orders > 1
ORDER BY num_orders DESC;