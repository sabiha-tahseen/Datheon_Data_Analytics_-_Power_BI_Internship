-- Superstore Sales Analysis: 10 Business Questions
-- Run these queries against shop.db in SQLite.

-- 1. What is the total sales revenue?
SELECT ROUND(SUM(sales), 2) AS total_sales
FROM sales;

-- 2. What is the total profit?
SELECT ROUND(SUM(profit), 2) AS total_profit
FROM sales;

-- 3. Who are the top 10 customers by sales? (JOIN)
SELECT c.customer_id, c.customer_name,
       ROUND(SUM(s.sales), 2) AS total_sales
FROM sales AS s
JOIN customers AS c ON s.customer_id = c.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_sales DESC
LIMIT 10;

-- 4. Which product category generates the highest sales?
SELECT category, ROUND(SUM(sales), 2) AS total_sales
FROM sales
GROUP BY category
ORDER BY total_sales DESC;

-- 5. How much sales does each region generate?
SELECT region, ROUND(SUM(sales), 2) AS total_sales
FROM sales
GROUP BY region
ORDER BY total_sales DESC;

-- 6. Which products have an overall loss? (GROUP BY + HAVING)
SELECT product_name,
       ROUND(SUM(sales), 2) AS total_sales,
       ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY product_id, product_name
HAVING SUM(profit) < 0
ORDER BY total_profit ASC
LIMIT 10;

-- 7. Which customers generated more than $5,000 in sales? (JOIN + HAVING)
SELECT c.customer_id, c.customer_name,
       ROUND(SUM(s.sales), 2) AS total_sales
FROM sales AS s
JOIN customers AS c ON s.customer_id = c.customer_id
GROUP BY c.customer_id, c.customer_name
HAVING SUM(s.sales) > 5000
ORDER BY total_sales DESC;

-- 8. What is the yearly sales growth compared with the previous year?
WITH yearly_sales AS (
    SELECT CAST(strftime('%Y', order_date) AS INTEGER) AS sales_year,
           SUM(sales) AS total_sales
    FROM sales
    GROUP BY strftime('%Y', order_date)
),
growth AS (
    SELECT sales_year, total_sales,
           LAG(total_sales) OVER (ORDER BY sales_year) AS previous_year_sales
    FROM yearly_sales
)
SELECT sales_year,
       ROUND(total_sales, 2) AS total_sales,
       ROUND(previous_year_sales, 2) AS previous_year_sales,
       ROUND(
           100.0 * (total_sales - previous_year_sales) / previous_year_sales, 2
       ) AS growth_percentage
FROM growth
ORDER BY sales_year;

-- 9. What are the top 5 products by sales in each category?
WITH product_sales AS (
    SELECT category, product_name,
           SUM(sales) AS total_sales,
           ROW_NUMBER() OVER (
               PARTITION BY category ORDER BY SUM(sales) DESC
           ) AS product_rank
    FROM sales
    GROUP BY category, product_id, product_name
)
SELECT category, product_name, ROUND(total_sales, 2) AS total_sales,
       product_rank
FROM product_sales
WHERE product_rank <= 5
ORDER BY category, product_rank;

-- 10. Who are the top 3 customers in each region by sales?
WITH customer_region_sales AS (
    SELECT s.region, c.customer_id, c.customer_name,
           SUM(s.sales) AS total_sales,
           DENSE_RANK() OVER (
               PARTITION BY s.region ORDER BY SUM(s.sales) DESC
           ) AS customer_rank
    FROM sales AS s
    JOIN customers AS c ON s.customer_id = c.customer_id
    GROUP BY s.region, c.customer_id, c.customer_name
)
SELECT region, customer_id, customer_name,
       ROUND(total_sales, 2) AS total_sales, customer_rank
FROM customer_region_sales
WHERE customer_rank <= 3
ORDER BY region, customer_rank;
