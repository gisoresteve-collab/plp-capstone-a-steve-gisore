"""
03_load_sqlite.py

Loads the prepared retail sales and inventory datasets
into a SQLite database for SQL analysis.
"""

from pathlib import Path
import sqlite3
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = ROOT / "data" / "processed"

SALES_FILE = PROCESSED_DIR / "clean_sales.csv"
INVENTORY_FILE = PROCESSED_DIR / "clean_inventory.csv"
DATABASE_FILE = PROCESSED_DIR / "retail_analysis.db"


def load_tables():
    """Load both cleaned datasets into SQLite."""

    if not SALES_FILE.exists():
        raise FileNotFoundError(SALES_FILE)

    if not INVENTORY_FILE.exists():
        raise FileNotFoundError(INVENTORY_FILE)

    print("Reading cleaned datasets...")

    sales = pd.read_csv(SALES_FILE)
    inventory = pd.read_csv(INVENTORY_FILE)

    print("Sales rows:", len(sales))
    print("Inventory rows:", len(inventory))

    with sqlite3.connect(DATABASE_FILE) as connection:

        sales.to_sql(
            "sales_clean",
            connection,
            if_exists="replace",
            index=False
        )

        inventory.to_sql(
            "inventory_clean",
            connection,
            if_exists="replace",
            index=False
        )

        # Indexes support joins and date-based queries.
        connection.execute(
            "CREATE INDEX IF NOT EXISTS idx_sales_product_store "
            "ON sales_clean ('Product No', Store)"
        )

        connection.execute(
            "CREATE INDEX IF NOT EXISTS idx_inventory_product_store "
            "ON inventory_clean ('Product No', Store)"
        )

        connection.execute(
            "CREATE INDEX IF NOT EXISTS idx_sales_date "
            "ON sales_clean ('Transaction Date')"
        )

        connection.execute(
            "CREATE INDEX IF NOT EXISTS idx_inventory_dates "
            "ON inventory_clean ('Start Date', 'End Date')"
        )

        # Verify the database tables.
        sales_count = connection.execute(
            "SELECT COUNT(*) FROM sales_clean"
        ).fetchone()[0]

        inventory_count = connection.execute(
            "SELECT COUNT(*) FROM inventory_clean"
        ).fetchone()[0]

        tables = connection.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type='table' ORDER BY name"
        ).fetchall()

        print("\nDATABASE VALIDATION")
        print("-------------------")
        print("Database:", DATABASE_FILE)
        print("Tables:", [table[0] for table in tables])
        print("Sales rows loaded:", sales_count)
        print("Inventory rows loaded:", inventory_count)

        assert sales_count == len(sales)
        assert inventory_count == len(inventory)

        print("\nSUCCESS: Both tables loaded and verified.")


if __name__ == "__main__":
    load_tables()
