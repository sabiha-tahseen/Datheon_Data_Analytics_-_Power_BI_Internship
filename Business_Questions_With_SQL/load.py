"""
Load and clean the Superstore CSV into a SQLite database.
Run: python load.py
Dependency: pip install pandas
"""
import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "superstore_sales.csv"
DB_FILE = BASE_DIR / "shop.db"

def main():
    if not CSV_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {CSV_FILE}")

    df = pd.read_csv(CSV_FILE)

    # Remove completely blank rows and exact duplicate rows.
    df = df.dropna(how="all").drop_duplicates()

    # Keep actual sales records. The supplied file also contains non-sales/
    # appended rows; valid sales rows have a numeric Sales value and valid Order Date.
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
    df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["Discount"] = pd.to_numeric(df["Discount"], errors="coerce")
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")

    df = df.dropna(subset=[
        "Row ID", "Order ID", "Order Date", "Customer ID",
        "Product ID", "Sales", "Profit", "Quantity", "Discount"
    ]).copy()

    # Normalize dates for SQLite and convert IDs to text.
    df["Order Date"] = df["Order Date"].dt.strftime("%Y-%m-%d")
    df["Ship Date"] = df["Ship Date"].dt.strftime("%Y-%m-%d")
    df["Row ID"] = pd.to_numeric(df["Row ID"], errors="coerce").astype("Int64")
    df["Postal Code"] = pd.to_numeric(df["Postal Code"], errors="coerce")

    # Split customer details into a separate dimension table.
    customers = df[["Customer ID", "Customer Name", "Segment"]].drop_duplicates(
        subset=["Customer ID"]
    ).rename(columns={
        "Customer ID": "customer_id",
        "Customer Name": "customer_name",
        "Segment": "segment"
    })

    sales = df.rename(columns={
        "Row ID": "row_id",
        "Order ID": "order_id",
        "Order Date": "order_date",
        "Ship Date": "ship_date",
        "Ship Mode": "ship_mode",
        "Customer ID": "customer_id",
        "Country": "country",
        "City": "city",
        "State": "state",
        "Postal Code": "postal_code",
        "Region": "region",
        "Product ID": "product_id",
        "Category": "category",
        "Sub-Category": "sub_category",
        "Product Name": "product_name",
        "Sales": "sales",
        "Quantity": "quantity",
        "Discount": "discount",
        "Profit": "profit"
    })

    sales = sales[[
        "row_id", "order_id", "order_date", "ship_date", "ship_mode",
        "customer_id", "country", "city", "state", "postal_code",
        "region", "product_id", "category", "sub_category", "product_name",
        "sales", "quantity", "discount", "profit"
    ]]

    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("DROP TABLE IF EXISTS sales")
        conn.execute("DROP TABLE IF EXISTS customers")
        conn.execute("""
            CREATE TABLE customers (
                customer_id TEXT PRIMARY KEY,
                customer_name TEXT NOT NULL,
                segment TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE sales (
                row_id INTEGER PRIMARY KEY,
                order_id TEXT NOT NULL,
                order_date TEXT NOT NULL,
                ship_date TEXT,
                ship_mode TEXT,
                customer_id TEXT NOT NULL,
                country TEXT,
                city TEXT,
                state TEXT,
                postal_code REAL,
                region TEXT,
                product_id TEXT,
                category TEXT,
                sub_category TEXT,
                product_name TEXT,
                sales REAL NOT NULL,
                quantity INTEGER,
                discount REAL,
                profit REAL,
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            )
        """)
        customers.to_sql("customers", conn, if_exists="append", index=False)
        sales.to_sql("sales", conn, if_exists="append", index=False)

        row_count = conn.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
        total_sales = conn.execute("SELECT ROUND(SUM(sales), 2) FROM sales").fetchone()[0]
        customer_count = conn.execute("SELECT COUNT(*) FROM customers").fetchone()[0]

    print(f"Database created: {DB_FILE}")
    print(f"Sales rows loaded: {row_count:,}")
    print(f"Unique customers: {customer_count:,}")
    print(f"Total sales: ${total_sales:,.2f}")

if __name__ == "__main__":
    main()
