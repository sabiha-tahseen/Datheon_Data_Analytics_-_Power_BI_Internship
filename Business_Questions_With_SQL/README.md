# Superstore Sales Analysis Using SQL

## Objective
Clean the Superstore sales CSV, load it into SQLite, and answer ten business questions using SQL.

## Tools
- Python 3
- pandas
- SQLite
- SQL (JOIN, GROUP BY, HAVING, CTEs, window functions)

## Project files
- `superstore_sales.csv` — original supplied dataset
- `load.py` — cleans the source data and creates `shop.db`
- `shop.db` — SQLite database with `customers` and `sales` tables
- `questions.sql` — ten business questions and their SQL queries
- `report.md` — results and one-sentence business interpretations

## Run the project
1. Install Python 3.
2. Install pandas: `python -m pip install pandas`
3. Keep `superstore_sales.csv` in this folder.
4. Run: `python load.py`
5. Open `shop.db` using DB Browser for SQLite or the SQLite extension in VS Code.
6. Run the queries in `questions.sql`.

## Data preparation
The supplied CSV contains blank/non-sales appended rows and repeated rows. The loader removes fully blank rows and exact duplicates, then retains valid sales records with valid dates and numeric sales/profit fields. Customer information is stored separately and linked to sales using `customer_id`.

## Notes
The report results are based on the supplied dataset. Currency values are shown in USD, as the dataset represents the US Superstore.
