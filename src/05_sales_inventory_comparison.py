"""
05_sales_inventory_comparison.py

Compares sales by product category with inventory records
active on the reporting cutoff date.

The inventory figures are a snapshot, not a stock-turnover measure.
Raw source files are read only and are never modified.
"""

from pathlib import Path
import pandas as pd


# ---------------------------------------------------------
# 1. PROJECT PATHS AND REPORTING CUTOFF
# ---------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

SALES_FILE = PROJECT_ROOT / "data" / "raw" / "retail_sales_ml_apl.csv"
INVENTORY_FILE = PROJECT_ROOT / "data" / "raw" / "retail_inventory_ml_apl.csv"

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "sales_inventory_category_comparison.csv"

CUTOFF_DATE = pd.Timestamp("2026-04-24")


# ---------------------------------------------------------
# 2. CHECK INPUT FILES
# ---------------------------------------------------------

def check_input_files():
    """Stop execution if either required source file is missing."""

    for file_path in [SALES_FILE, INVENTORY_FILE]:
        if not file_path.exists():
            raise FileNotFoundError(
                f"Required source file not found: {file_path}"
            )


# ---------------------------------------------------------
# 3. LOAD AND PREPARE SALES DATA
# ---------------------------------------------------------

def prepare_sales():
    """Load sales data and calculate category-level sales measures."""

    required_columns = [
        "Product Category",
        "Sales Amount",
        "Qty Sold",
        "Number of Transactions",
        "Is Return",
    ]

    sales = pd.read_csv(SALES_FILE)

    missing = [col for col in required_columns if col not in sales.columns]
    if missing:
        raise ValueError(f"Missing sales columns: {missing}")

    for col in [
        "Sales Amount",
        "Qty Sold",
        "Number of Transactions",
        "Is Return",
    ]:
        sales[col] = pd.to_numeric(sales[col], errors="coerce")

    if sales[required_columns].isna().any().any():
        raise ValueError(
            "Missing or non-numeric values found in required sales fields."
        )

    sales_summary = (
        sales.groupby("Product Category", dropna=False)
        .agg(
            Sales_Records=("Product Category", "size"),
            Net_Sales=("Sales Amount", "sum"),
            Net_Quantity=("Qty Sold", "sum"),
            Recorded_Transactions=("Number of Transactions", "sum"),
        )
    )

    ordinary_sales = (
        sales.loc[sales["Is Return"] == 0]
        .groupby("Product Category")["Sales Amount"]
        .sum()
        .rename("Ordinary_Sales")
    )

    # Return amounts are negative in the source data.
    # Multiply by -1 to display their value as a positive amount.
    return_value = (
        sales.loc[sales["Is Return"] == 1]
        .groupby("Product Category")["Sales Amount"]
        .sum()
        .mul(-1)
        .rename("Return_Value")
    )

    sales_summary = sales_summary.join(ordinary_sales).join(return_value)

    sales_summary[["Ordinary_Sales", "Return_Value"]] = (
        sales_summary[["Ordinary_Sales", "Return_Value"]].fillna(0)
    )

    return sales, sales_summary


# ---------------------------------------------------------
# 4. LOAD AND FILTER INVENTORY DATA
# ---------------------------------------------------------

def prepare_inventory():
    """Select inventory records active on the reporting cutoff date."""

    required_columns = [
        "Product Category",
        "Product No",
        "Start Date",
        "End Date",
        "Qty on hand",
        "Cost of Stocks",
    ]

    inventory = pd.read_csv(INVENTORY_FILE)

    missing = [
        col for col in required_columns if col not in inventory.columns
    ]
    if missing:
        raise ValueError(f"Missing inventory columns: {missing}")

    inventory["Start Date"] = pd.to_datetime(
        inventory["Start Date"], errors="coerce"
    )

    # Replace the open-ended date sentinel before parsing.
    end_text = inventory["End Date"].astype(str)
    end_text = end_text.where(
        ~end_text.str.startswith("9999"),
        "2100-01-01",
    )

    inventory["End Date"] = pd.to_datetime(
        end_text, errors="coerce"
    )

    for col in ["Qty on hand", "Cost of Stocks"]:
        inventory[col] = pd.to_numeric(
            inventory[col], errors="coerce"
        )

    if inventory[
        ["Start Date", "End Date", "Qty on hand", "Cost of Stocks"]
    ].isna().any().any():
        raise ValueError(
            "Invalid dates or missing numeric values found in required "
            "inventory fields."
        )

    active = inventory.loc[
        (inventory["Start Date"] <= CUTOFF_DATE)
        & (inventory["End Date"] >= CUTOFF_DATE)
    ].copy()

    # Count and value only positive stock quantities for these measures.
    active["Positive_Stock_Quantity"] = (
        active["Qty on hand"].clip(lower=0)
    )

    active["Provisional_Positive_Stock_Cost"] = (
        active["Cost of Stocks"].where(
            active["Qty on hand"] > 0, 0
        )
    )

    inventory_summary = (
        active.groupby("Product Category", dropna=False)
        .agg(
            Active_Inventory_Records=("Product Category", "size"),
            Unique_Products=("Product No", "nunique"),
            Positive_Stock_Records=(
                "Qty on hand",
                lambda values: (values > 0).sum(),
            ),
            Positive_Stock_Quantity=(
                "Positive_Stock_Quantity", "sum"
            ),
            Provisional_Positive_Stock_Cost=(
                "Provisional_Positive_Stock_Cost", "sum"
            ),
            Zero_Quantity_Records=(
                "Qty on hand",
                lambda values: (values == 0).sum(),
            ),
            Negative_Quantity_Records=(
                "Qty on hand",
                lambda values: (values < 0).sum(),
            ),
        )
    )

    return active, inventory_summary


# ---------------------------------------------------------
# 5. COMBINE SALES AND INVENTORY SUMMARIES
# ---------------------------------------------------------

def compare_categories(sales_summary, inventory_summary):
    """Join the two summaries and identify category matches."""

    comparison = sales_summary.join(
        inventory_summary,
        how="left",
    )

    comparison["Inventory_Category_Match"] = (
        comparison["Active_Inventory_Records"].notna()
    )

    numeric_columns = comparison.select_dtypes(
        include="number"
    ).columns

    comparison[numeric_columns] = (
        comparison[numeric_columns].fillna(0)
    )

    comparison = comparison.sort_values(
        "Net_Sales", ascending=False
    )

    return comparison


# ---------------------------------------------------------
# 6. VALIDATE RECONCILIATIONS
# ---------------------------------------------------------

def validate_results(
    sales,
    active_inventory,
    sales_summary,
    inventory_summary,
    comparison,
):
    """Check that category summaries reconcile to source data."""

    assert sales_summary["Sales_Records"].sum() == len(sales)

    assert abs(
        sales_summary["Net_Sales"].sum()
        - sales["Sales Amount"].sum()
    ) < 0.01

    assert (
        sales_summary["Recorded_Transactions"].sum()
        == sales["Number of Transactions"].sum()
    )

    assert (
        inventory_summary["Active_Inventory_Records"].sum()
        == len(active_inventory)
    )

    assert comparison["Inventory_Category_Match"].all(), (
        "At least one sales category has no active inventory category."
    )

    assert len(comparison) == sales["Product Category"].nunique()

    print("\nRECONCILIATION CHECKS")
    print("---------------------")
    print("Sales records:", len(sales))
    print("Sales categories:", len(sales_summary))
    print("Net sales:", round(sales["Sales Amount"].sum(), 2))
    print(
        "Recorded transactions:",
        int(sales["Number of Transactions"].sum()),
    )
    print("Active inventory records:", len(active_inventory))
    print("Active inventory categories:", len(inventory_summary))
    print(
        "Positive stock quantity:",
        int(active_inventory.loc[
            active_inventory["Qty on hand"] > 0,
            "Qty on hand"
        ].sum()),
    )
    print(
        "Provisional positive stock cost:",
        round(
            active_inventory.loc[
                active_inventory["Qty on hand"] > 0,
                "Cost of Stocks"
            ].sum(),
            2,
        ),
    )
    print(
        "Zero-quantity records:",
        int((active_inventory["Qty on hand"] == 0).sum()),
    )
    print(
        "Negative-quantity records:",
        int((active_inventory["Qty on hand"] < 0).sum()),
    )
    print(
        "Sales categories matched to inventory:",
        int(comparison["Inventory_Category_Match"].sum()),
    )


# ---------------------------------------------------------
# 7. SAVE OUTPUT
# ---------------------------------------------------------

def main():
    check_input_files()

    sales, sales_summary = prepare_sales()

    active_inventory, inventory_summary = prepare_inventory()

    comparison = compare_categories(
        sales_summary,
        inventory_summary,
    )

    validate_results(
        sales,
        active_inventory,
        sales_summary,
        inventory_summary,
        comparison,
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    comparison.to_csv(OUTPUT_FILE, index=True)

    print("\nCATEGORY COMPARISON")
    print("-------------------")
    print(comparison.to_string())

    print("\nOutput saved to:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()
