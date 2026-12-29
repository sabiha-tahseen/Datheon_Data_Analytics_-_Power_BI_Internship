# Superstore Sales Analysis — SQL Business Questions

## 1. Project objective
Clean the supplied Superstore CSV, load valid sales records into SQLite, and answer ten business questions using basic and advanced SQL.

## 2. Data cleaning and database design
- Source CSV rows: **10,800**.
- Removed fully blank rows and exact duplicate rows.
- Removed non-sales/appended rows that did not contain a valid order date and numeric sales/profit values.
- Converted order and ship dates to `YYYY-MM-DD` and numeric fields to numeric types.
- Kept missing postal codes as NULL rather than inventing values.
- Split customer details into a `customers` table and linked `sales.customer_id` to `customers.customer_id` with a foreign key.
- Valid sales rows loaded: **9,994**.
- Unique customers loaded: **793**.

Database tables:
- `customers(customer_id, customer_name, segment)`
- `sales(row_id, order_id, order_date, ship_date, ship_mode, customer_id, country, city, state, postal_code, region, product_id, category, sub_category, product_name, sales, quantity, discount, profit)`

## 3. Data validation
- Sales row count: **9,994**
- Total sales check: **$2,297,200.86**
- Unique customer count: **793**

## 4. Business questions, SQL queries and results

### 1. 1. What is the total sales revenue?

**SQL query**

```sql
SELECT ROUND(SUM(sales), 2) AS total_sales
FROM sales;
```

**Result**

| total_sales |
| --- |
| 2,297,200.86 |

**One-sentence answer:** The database contains $2,297,200.86 in total sales revenue.

### 2. 2. What is the total profit?

**SQL query**

```sql
SELECT ROUND(SUM(profit), 2) AS total_profit
FROM sales;
```

**Result**

| total_profit |
| --- |
| 286,397.02 |

**One-sentence answer:** The overall profit across all valid sales records is $286,397.02.

### 3. 3. Who are the top 10 customers by sales? (JOIN)

**SQL query**

```sql
SELECT c.customer_id, c.customer_name,
       ROUND(SUM(s.sales), 2) AS total_sales
FROM sales AS s
JOIN customers AS c ON s.customer_id = c.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_sales DESC
LIMIT 10;
```

**Result**

| customer_id | customer_name | total_sales |
| --- | --- | --- |
| SM-20320 | Sean Miller | 25,043.05 |
| TC-20980 | Tamara Chand | 19,052.22 |
| RB-19360 | Raymond Buch | 15,117.34 |
| TA-21385 | Tom Ashbrook | 14,595.62 |
| AB-10105 | Adrian Barton | 14,473.57 |
| KL-16645 | Ken Lonsdale | 14,175.23 |
| SC-20095 | Sanjit Chand | 14,142.33 |
| HL-15040 | Hunter Lopez | 12,873.30 |
| SE-20110 | Sanjit Engle | 12,209.44 |
| CC-12370 | Christopher Conant | 12,129.07 |

**One-sentence answer:** Sean Miller is the highest-sales customer, generating $25,043.05.

### 4. 4. Which product category generates the highest sales?

**SQL query**

```sql
SELECT category, ROUND(SUM(sales), 2) AS total_sales
FROM sales
GROUP BY category
ORDER BY total_sales DESC;
```

**Result**

| category | total_sales |
| --- | --- |
| Technology | 836,154.03 |
| Furniture | 741,999.80 |
| Office Supplies | 719,047.03 |

**One-sentence answer:** Technology is the highest-revenue category, with $836,154.03 in sales.

### 5. 5. How much sales does each region generate?

**SQL query**

```sql
SELECT region, ROUND(SUM(sales), 2) AS total_sales
FROM sales
GROUP BY region
ORDER BY total_sales DESC;
```

**Result**

| region | total_sales |
| --- | --- |
| West | 725,457.82 |
| East | 678,781.24 |
| Central | 501,239.89 |
| South | 391,721.91 |

**One-sentence answer:** West is the highest-sales region, generating $725,457.82.

### 6. 6. Which products have an overall loss? (GROUP BY + HAVING)

**SQL query**

```sql
SELECT product_name,
       ROUND(SUM(sales), 2) AS total_sales,
       ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY product_id, product_name
HAVING SUM(profit) < 0
ORDER BY total_profit ASC
LIMIT 10;
```

**Result**

| product_name | total_sales | total_profit |
| --- | --- | --- |
| Cubify CubeX 3D Printer Double Head Print | 11,099.96 | -8,879.97 |
| Lexmark MX611dhe Monochrome Laser Printer | 16,829.90 | -4,589.97 |
| Cubify CubeX 3D Printer Triple Head Print | 7,999.98 | -3,839.99 |
| Chromcraft Bull-Nose Wood Oval Conference Tables & Bases | 9,917.64 | -2,876.12 |
| Bush Advantage Collection Racetrack Conference Table | 9,544.73 | -1,934.40 |
| GBC DocuBind P400 Electric Binding System | 17,965.07 | -1,878.17 |
| Cisco TelePresence System EX90 Videoconferencing Unit | 22,638.48 | -1,811.08 |
| Martin Yale Chadless Opener Electric Letter Opener | 16,656.20 | -1,299.18 |
| Balt Solid Wood Round Tables | 6,518.75 | -1,201.06 |
| BoxOffice By Design Rectangular and Half-Moon Meeting Room Tables | 1,706.25 | -1,148.44 |

**One-sentence answer:** The query lists the ten most loss-making products; Cubify CubeX 3D Printer Double Head Print has the lowest total profit at $-8,879.97.

### 7. 7. Which customers generated more than $5,000 in sales? (JOIN + HAVING)

**SQL query**

```sql
SELECT c.customer_id, c.customer_name,
       ROUND(SUM(s.sales), 2) AS total_sales
FROM sales AS s
JOIN customers AS c ON s.customer_id = c.customer_id
GROUP BY c.customer_id, c.customer_name
HAVING SUM(s.sales) > 5000
ORDER BY total_sales DESC;
```

**Result**

| customer_id | customer_name | total_sales |
| --- | --- | --- |
| SM-20320 | Sean Miller | 25,043.05 |
| TC-20980 | Tamara Chand | 19,052.22 |
| RB-19360 | Raymond Buch | 15,117.34 |
| TA-21385 | Tom Ashbrook | 14,595.62 |
| AB-10105 | Adrian Barton | 14,473.57 |
| KL-16645 | Ken Lonsdale | 14,175.23 |
| SC-20095 | Sanjit Chand | 14,142.33 |
| HL-15040 | Hunter Lopez | 12,873.30 |
| SE-20110 | Sanjit Engle | 12,209.44 |
| CC-12370 | Christopher Conant | 12,129.07 |
| TS-21370 | Todd Sumrall | 11,891.75 |
| GT-14710 | Greg Tran | 11,820.12 |
| BM-11140 | Becky Martin | 11,789.63 |
| SV-20365 | Seth Vernon | 11,470.95 |
| CJ-12010 | Caroline Jumper | 11,164.97 |
| CL-12565 | Clay Ludtke | 10,880.55 |
| ME-17320 | Maria Etezadi | 10,663.73 |
| KF-16285 | Karen Ferguson | 10,604.27 |
| BS-11365 | Bill Shonely | 10,501.65 |
| EH-13765 | Edward Hooks | 10,310.88 |
| JL-15835 | John Lee | 9,799.92 |
| GT-14635 | Grant Thornton | 9,351.21 |
| HW-14935 | Helen Wasserman | 9,300.25 |
| TB-21400 | Tom Boeckenhauer | 9,133.99 |
| PF-19120 | Peter Fuller | 9,062.86 |
| CM-12385 | Christopher Martinez | 8,954.02 |
| JD-16150 | Justin Deggeller | 8,828.03 |
| JE-15715 | Joe Elijah | 8,697.84 |
| LA-16780 | Laura Armstrong | 8,673.22 |
| PK-19075 | Pete Kriz | 8,646.93 |
| DR-12940 | Daniel Raglin | 8,350.87 |
| NF-18385 | Natalie Fritzler | 8,322.83 |
| KD-16270 | Karen Daniels | 8,282.36 |
| NC-18535 | Nick Crebassa | 8,241.74 |
| HM-14860 | Harry Marie | 8,236.76 |
| KD-16495 | Keith Dawkins | 8,181.26 |
| SB-20290 | Sean Braxton | 8,057.89 |
| ZC-21910 | Zuschuss Carroll | 8,025.71 |
| JH-15985 | Joseph Holt | 7,955.00 |
| NP-18700 | Nora Preis | 7,903.18 |
| AH-10690 | Anna Häberlin | 7,888.29 |
| AB-10060 | Adam Bellavance | 7,755.62 |
| JE-15610 | Jim Epp | 7,754.98 |
| JW-15220 | Jane Waco | 7,721.71 |
| LC-16885 | Lena Creighton | 7,663.13 |
| JM-15865 | John Murray | 7,625.08 |
| JD-15895 | Jonathan Doherty | 7,610.86 |
| PO-18850 | Patrick O'Brill | 7,473.83 |
| MS-17365 | Maribeth Schnelling | 7,443.69 |
| RW-19540 | Rick Wilson | 7,397.40 |
| BM-11650 | Brian Moss | 7,294.19 |
| PP-18955 | Paul Prost | 7,252.61 |
| NW-18400 | Natalie Webber | 7,234.01 |
| Dp-13240 | Dean percer | 7,198.76 |
| FH-14365 | Fred Hopkins | 6,987.20 |
| RH-19510 | Rick Huthwaite | 6,979.18 |
| PS-19045 | Penelope Sewall | 6,843.63 |
| BB-11545 | Brenda Bowman | 6,765.73 |
| JE-15745 | Joel Eaton | 6,760.81 |
| YS-21880 | Yana Sorensen | 6,720.44 |
| AR-10540 | Andy Reiter | 6,608.45 |
| DR-12880 | Dan Reichenbach | 6,528.03 |
| GK-14620 | Grace Kelly | 6,497.27 |
| JA-15970 | Joseph Airdo | 6,491.03 |
| NM-18445 | Nathan Mautz | 6,459.34 |
| VD-21670 | Valerie Dominguez | 6,442.25 |
| SB-20185 | Sarah Brown | 6,411.00 |
| JG-15160 | James Galang | 6,366.39 |
| DM-13015 | Darrin Martin | 6,345.10 |
| CM-12655 | Corinna Mitchell | 6,339.56 |
| MJ-17740 | Max Jones | 6,320.75 |
| BH-11710 | Brosina Hoffman | 6,255.35 |
| RL-19615 | Rob Lucas | 6,234.91 |
| WB-21850 | William Brown | 6,160.10 |
| VW-21775 | Victoria Wilson | 6,134.04 |
| SD-20485 | Shirley Daniels | 6,121.11 |
| QJ-19255 | Quincy Jones | 6,108.34 |
| AD-10180 | Alan Dominguez | 6,106.88 |
| CB-12025 | Cassandra Brandow | 6,076.14 |
| GM-14695 | Greg Maxwell | 6,049.97 |
| SC-20380 | Shahid Collister | 5,992.54 |
| KH-16690 | Kristen Hastings | 5,990.80 |
| RM-19675 | Robert Marley | 5,979.10 |
| KH-16510 | Keith Herrera | 5,952.86 |
| BF-11170 | Ben Ferrer | 5,907.97 |
| CP-12340 | Christine Phan | 5,888.27 |
| BD-11320 | Bill Donatelli | 5,718.52 |
| CS-12505 | Cindy Stewart | 5,690.05 |
| AM-10705 | Anne McFarland | 5,664.02 |
| RB-19795 | Ross Baird | 5,633.32 |
| KM-16375 | Katherine Murray | 5,620.19 |
| AA-10315 | Alex Avila | 5,563.56 |
| SM-20950 | Suzanne McNair | 5,563.39 |
| NP-18325 | Naresj Patel | 5,529.62 |
| AC-10450 | Amy Cox | 5,527.85 |
| MH-18115 | Mick Hernandez | 5,503.09 |
| DP-13390 | Dennis Pardue | 5,480.72 |
| EP-13915 | Emily Phan | 5,478.06 |
| YC-21895 | Yoseph Carroll | 5,454.35 |
| SP-20620 | Stefania Perrino | 5,440.32 |
| LW-17215 | Luke Weiss | 5,420.51 |
| CP-12085 | Cathy Prescott | 5,402.25 |
| TS-21205 | Thomas Seio | 5,371.09 |
| TT-21460 | Tonja Turnell | 5,364.81 |
| MW-18220 | Mitch Webber | 5,341.90 |
| TP-21415 | Tom Prescott | 5,329.00 |
| TW-21025 | Tamara Willingham | 5,278.83 |
| DW-13480 | Dianna Wilson | 5,271.63 |
| MW-18235 | Mitch Willingham | 5,253.88 |
| HR-14830 | Harold Ryan | 5,248.79 |
| SC-20725 | Steven Cartwright | 5,226.21 |
| RP-19390 | Resi Pölking | 5,153.08 |
| LR-16915 | Lena Radford | 5,142.89 |
| MP-18175 | Mike Pelletier | 5,087.92 |
| AA-10645 | Anna Andreadi | 5,086.94 |
| IL-15100 | Ivan Liston | 5,040.74 |
| KL-16555 | Kelly Lampkin | 5,016.49 |

**One-sentence answer:** 117 customers generated more than $5,000 in sales; Sean Miller ranks first in this group.

### 8. 8. What is the yearly sales growth compared with the previous year?

**SQL query**

```sql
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
```

**Result**

| sales_year | total_sales | previous_year_sales | growth_percentage |
| --- | --- | --- | --- |
| 2015 | 484,247.50 | None | None |
| 2016 | 470,532.51 | 484,247.50 | -2.83 |
| 2017 | 609,205.60 | 470,532.51 | 29.47 |
| 2018 | 733,215.26 | 609,205.60 | 20.36 |

**One-sentence answer:** The yearly comparison shows sales growth or decline against the previous year; the first year has no prior-year comparison.

### 9. 9. What are the top 5 products by sales in each category?

**SQL query**

```sql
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
```

**Result**

| category | product_name | total_sales | product_rank |
| --- | --- | --- | --- |
| Furniture | HON 5400 Series Task Chairs for Big and Tall | 21,870.58 | 1 |
| Furniture | Riverside Palais Royal Lawyers Bookcase, Royale Cherry Finish | 15,610.97 | 2 |
| Furniture | Bretford Rectangular Conference Table Tops | 12,995.29 | 3 |
| Furniture | Global Troy Executive Leather Low-Back Tilter | 12,975.38 | 4 |
| Furniture | SAFCO Arco Folding Chair | 11,572.78 | 5 |
| Office Supplies | Fellowes PB500 Electric Punch Plastic Comb Binding Machine with Manual Bind | 27,453.38 | 1 |
| Office Supplies | GBC DocuBind TL300 Electric Binding System | 19,823.48 | 2 |
| Office Supplies | GBC Ibimaster 500 Manual ProClick Binding System | 19,024.50 | 3 |
| Office Supplies | GBC DocuBind P400 Electric Binding System | 17,965.07 | 4 |
| Office Supplies | High Speed Automatic Electric Letter Opener | 17,030.31 | 5 |
| Technology | Canon imageCLASS 2200 Advanced Copier | 61,599.82 | 1 |
| Technology | Cisco TelePresence System EX90 Videoconferencing Unit | 22,638.48 | 2 |
| Technology | Hewlett Packard LaserJet 3310 Copier | 18,839.69 | 3 |
| Technology | HP Designjet T520 Inkjet Large Format Printer - 24" Color | 18,374.90 | 4 |
| Technology | Lexmark MX611dhe Monochrome Laser Printer | 16,829.90 | 5 |

**One-sentence answer:** The query ranks the five highest-sales products separately within each product category.

### 10. 10. Who are the top 3 customers in each region by sales?

**SQL query**

```sql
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
```

**Result**

| region | customer_id | customer_name | total_sales | customer_rank |
| --- | --- | --- | --- | --- |
| Central | TC-20980 | Tamara Chand | 18,437.14 | 1 |
| Central | AB-10105 | Adrian Barton | 12,181.59 | 2 |
| Central | BM-11140 | Becky Martin | 10,539.90 | 3 |
| East | TA-21385 | Tom Ashbrook | 13,723.50 | 1 |
| East | HL-15040 | Hunter Lopez | 10,522.55 | 2 |
| East | BS-11365 | Bill Shonely | 10,022.29 | 3 |
| South | SM-20320 | Sean Miller | 23,669.20 | 1 |
| South | SE-20110 | Sanjit Engle | 8,805.04 | 2 |
| South | GT-14635 | Grant Thornton | 8,167.42 | 3 |
| West | RB-19360 | Raymond Buch | 14,345.28 | 1 |
| West | KL-16645 | Ken Lonsdale | 8,472.39 | 2 |
| West | EH-13765 | Edward Hooks | 7,447.77 | 3 |

**One-sentence answer:** The query ranks customers within each region and returns the top three positions per region.

## 5. Conclusion
The SQL analysis converts the raw Superstore file into a relational SQLite database and answers ten business questions. The queries demonstrate aggregation, filtering, customer joins, common table expressions, and window functions for year-over-year growth and rankings.

## 6. How to reproduce
Run `python -m pip install pandas`, then `python load.py`. Open `shop.db` in DB Browser for SQLite and execute the statements in `questions.sql`. The loader recreates the database each time it runs.
