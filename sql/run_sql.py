"""
BazaarLens - SQL ko asal me chalane wali file
=============================================
Ye file woh connection banati hai jo pehle missing tha.

Kaise kaam karta hai, 3 step me:
  Step 1: data/*.csv ko padh ke SQLite database me table bana do
          orders.csv  -> orders table
          products.csv -> products table, aise hi sab
  Step 2: sqlite3.connect() se database se judo (yehi beech wala connection hai)
  Step 3: sql/analysis_queries.sql ki queries ko us database pe chalao,
          answer table me wapas milega

Chalane ke liye:
    python run_sql.py

Ye file bazaarlens/ folder me ho ya sql/ folder me ho,
dono jagah se chalegi. Database file bazaarlens.db
hamesha bazaarlens/ folder me banegi, use commit mat karna.
"""

import sqlite3
from pathlib import Path

import pandas as pd


def find_base_dir():
    """bazaarlens folder dhoondho, chahe file root me ho ya sql/ me ho."""
    here = Path(__file__).parent
    # Case 1: file bazaarlens/ me hai, data/ usi ke paas hai
    if (here / "data").exists():
        return here
    # Case 2: file sql/ me hai, data/ ek level upar hai
    if (here.parent / "data").exists():
        return here.parent
    return here


BASE_DIR = find_base_dir()
DATA_DIR = BASE_DIR / "data"
SQL_FILE = BASE_DIR / "sql" / "analysis_queries.sql"
DB_FILE = BASE_DIR / "bazaarlens.db"

# CSV file ka naam -> table ka naam
# orders.csv -> orders table, products.csv -> products table
TABLES = {
    "orders.csv": "orders",
    "order_items.csv": "order_items",
    "payments.csv": "payments",
    "products.csv": "products",
    "customers.csv": "customers",
    "returns.csv": "returns",
    "sellers.csv": "sellers",
}


def load_csvs_to_db(conn):
    """Step 1: Har CSV ko database me ek table bana do."""
    for csv_name, table_name in TABLES.items():
        csv_path = DATA_DIR / csv_name
        if not csv_path.exists():
            print(f"Skip: {csv_name} nahi mila")
            continue
        df = pd.read_csv(csv_path)
        # Agar table pehle se hai to replace kar do
        df.to_sql(table_name, conn, if_exists="replace", index=False)
        print(f"Table ban gayi: {table_name} ({len(df)} rows)")


def run_queries(conn):
    """Step 2 aur 3: SQL file padho, har query ko database pe chalao."""
    sql_text = SQL_FILE.read_text(encoding="utf-8")

    # Queries ko ';' se alag karo, '-- comment' wali lines hata do
    queries = []
    current = []
    for line in sql_text.splitlines():
        line = line.strip()
        if not line or line.startswith("--"):
            continue
        current.append(line)
        if line.endswith(";"):
            queries.append(" ".join(current))
            current = []

    print(f"\nTotal queries: {len(queries)}\n")

    for i, query in enumerate(queries, start=1):
        print(f"--- Query {i} ---")
        print(query)
        # Yehi woh line hai jo database se sawal poochti hai
        result = pd.read_sql_query(query, conn)
        print(result.to_string(index=False))
        print()


def main():
    # Step 2: Database se connection banao (yehi beech wala API hai)
    # bazaarlens.db file nahi hai to apne aap ban jayegi
    conn = sqlite3.connect(DB_FILE)
    try:
        load_csvs_to_db(conn)
        run_queries(conn)
        print("Ho gaya! Saari queries chal gayi.")
        print(f"Database file: {DB_FILE}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
