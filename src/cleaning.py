"""
02_clean_data.py

Reusable data preparation pipeline for the Retail Transactions
and Stocks Data capstone.

Inputs:
    data/raw/retail_sales_ml_apl.csv
    data/raw/retail_inventory_ml_apl.csv

Outputs:
    data/processed/clean_sales.csv
    data/processed/clean_inventory.csv
    data/processed/cleaning_log.csv
    data/processed/data_quality_audit.csv

The original raw files are never modified.
"""

from pathlib import Path
import pandas as pd
import numpy as np


# =========================================================
# 1. PATHS AND REQUIRED COLUMNS
# =========================================================

ROOT = Path(__file__).resolve().parent.parent

RAW_DIR = ROOT / "data" / "raw"
OUTPUT_DIR = ROOT / "data" / "processed"

SALES_FILE = RAW_DIR / "retail_sales_ml_apl.csv"
INVENTORY_FILE = RAW_DIR / "retail_inventory_ml_apl.csv"

CUTOFF_DATE = pd.Timestamp("2026-04-24")

SALES_REQUIRED = [
    "Transaction Date", "Sales Type", "Is Return",
    "Reason of Return", "Supplier", "Product No",
    "Product Description", "Product Division",
    "Product Category", "Product Subcategory",
    "Product Segment", "Store", "Sales Channel",
    "Qty Sold", "Sales Amount", "Cogs",
    "Number of Transactions"
]

INVENTORY_REQUIRED = [
    "Start Date", "End Date", "Stock Status",
    "Supplier", "Product No", "Product Description",
    "Product Division", "Product Category",
    "Product Subcategory", "Product Segment",
    "Store", "Store Type", "Sales Channel",
    "Qty on hand", "Stocks Selling Amount",
    "Cost of Stocks", "Stock Unit Selling Price",
    "Stock Unit Cost Price"
]


# =========================================================
# 2. AUDIT AND CLEANING LOGS
# =========================================================

audit_records = []
cleaning_records = []


def add_audit(dataset, dimension, check, affected, finding):
    """Record a data-quality check."""

    audit_records.append({
        "Dataset": dataset,
        "Dimension": dimension,
        "Check": check,
        "Affected_Records": int(affected),
        "Finding": finding
    })


def add_cleaning_log(dataset, action, affected, treatment, reason):
    """Record a cleaning or preservation decision."""

    cleaning_records.append({
        "Dataset": dataset,
        "Action": action,
        "Affected_Records": int(affected),
        "Treatment": treatment,
        "Reason": reason
    })


# =========================================================
# 3. COMMON VALIDATION
# =========================================================

def validate_columns(df, required_columns, dataset):
    """Confirm that all expected source columns exist."""

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"{dataset}: missing required columns: {missing}"
        )


def check_exact_duplicates(df, dataset):
    """Check exact duplicate rows without deleting them."""

    count = int(df.duplicated().sum())

    add_audit(
        dataset,
        "Uniqueness",
        "Exact duplicate rows",
        count,
        "Exact duplicate rows identified."
    )

    add_cleaning_log(
        dataset,
        "Exact duplicate check",
        count,
        "No rows removed by this check.",
        "Rows are preserved unless a duplicate is confirmed "
        "and a removal rule is justified."
    )


def check_missing_values(df, dataset):
    """Audit missing values in every column."""

    for column in df.columns:
        count = int(df[column].isna().sum())

        add_audit(
            dataset,
            "Completeness",
            f"Missing values: {column}",
            count,
            "Missing values preserved and documented."
        )


def standardise_text(df, dataset):
    """Remove accidental leading/trailing whitespace in text fields."""

    total_changed = 0

    for column in df.select_dtypes(include=["object", "str"]).columns:
        original = df[column].copy()

        cleaned = df[column].map(
            lambda value: value.strip()
            if isinstance(value, str) else value
        )

        changed = int(
            (original.fillna("").astype(str)
             != cleaned.fillna("").astype(str)).sum()
        )

        df[column] = cleaned
        total_changed += changed

    add_audit(
        dataset,
        "Consistency",
        "Leading/trailing whitespace in text fields",
        total_changed,
        "Text fields checked for accidental surrounding whitespace."
    )

    add_cleaning_log(
        dataset,
        "Text whitespace standardisation",
        total_changed,
        "Removed leading and trailing whitespace where present.",
        "Prevents inconsistent text values caused by accidental spaces."
    )

    return df


# =========================================================
# 4. SALES DATA CLEANING
# =========================================================

def clean_sales():
    """Validate and prepare the sales dataset."""

    print("\nLoading sales source data...")

    sales = pd.read_csv(SALES_FILE)

    validate_columns(sales, SALES_REQUIRED, "Sales")

    original_rows = len(sales)

    check_exact_duplicates(sales, "Sales")
    check_missing_values(sales, "Sales")

    sales = standardise_text(sales, "Sales")

    # Date validity
    parsed_dates = pd.to_datetime(
        sales["Transaction Date"], errors="coerce"
    )

    invalid_dates = int(parsed_dates.isna().sum())

    add_audit(
        "Sales",
        "Validity",
        "Invalid transaction dates",
        invalid_dates,
        "Transaction dates must be valid calendar dates."
    )

    if invalid_dates:
        raise ValueError(
            "Sales contains invalid transaction dates. "
            "Review the source before proceeding."
        )

    sales["Transaction Date"] = parsed_dates.dt.strftime("%Y-%m-%d")

    add_cleaning_log(
        "Sales",
        "Transaction date standardisation",
        original_rows,
        "Converted valid dates to YYYY-MM-DD format.",
        "Provides a consistent date representation."
    )

    # Numeric validation
    numeric_columns = [
        "Is Return", "Qty Sold", "Sales Amount",
        "Cogs", "Number of Transactions"
    ]

    for column in numeric_columns:
        converted = pd.to_numeric(sales[column], errors="coerce")
        invalid = int(converted.isna().sum())

        add_audit(
            "Sales",
            "Validity",
            f"Numeric conversion: {column}",
            invalid,
            "Values must be interpretable as numeric."
        )

        if invalid:
            raise ValueError(
                f"Sales contains invalid numeric values in {column}."
            )

        sales[column] = converted

    # Return flag validation
    invalid_return_flags = int(
        (~sales["Is Return"].isin([0, 1])).sum()
    )

    add_audit(
        "Sales",
        "Validity",
        "Is Return must be 0 or 1",
        invalid_return_flags,
        "Only 0 and 1 are accepted."
    )

    if invalid_return_flags:
        raise ValueError("Unexpected Is Return values detected.")

    # Negative sales values are not automatically errors.
    negative_return_rows = int(
        (
            (sales["Is Return"] == 1)
            & (
                (sales["Qty Sold"] < 0)
                | (sales["Sales Amount"] < 0)
                | (sales["Cogs"] < 0)
            )
        ).sum()
    )

    negative_non_return_rows = int(
        (
            (sales["Is Return"] == 0)
            & (
                (sales["Qty Sold"] < 0)
                | (sales["Sales Amount"] < 0)
                | (sales["Cogs"] < 0)
            )
        ).sum()
    )

    add_audit(
        "Sales",
        "Accuracy",
        "Negative values on return records",
        negative_return_rows,
        "Negative return values are preserved as recorded."
    )

    add_audit(
        "Sales",
        "Validity",
        "Negative values on non-return records",
        negative_non_return_rows,
        "Flagged for review; no automatic deletion."
    )

    add_cleaning_log(
        "Sales",
        "Return-value treatment",
        negative_return_rows,
        "Preserved negative quantities, sales and COGS on returns.",
        "Negative values are part of the dataset's return accounting."
    )

    # Missing return reasons are preserved.
    missing_reasons = int(sales["Reason of Return"].isna().sum())

    add_cleaning_log(
        "Sales",
        "Missing return reasons",
        missing_reasons,
        "Preserved as missing; no imputation.",
        "The source contains no populated reason values, so "
        "inventing reasons would be misleading."
    )

    # Timeliness
    date_min = pd.to_datetime(sales["Transaction Date"]).min()
    date_max = pd.to_datetime(sales["Transaction Date"]).max()

    add_audit(
        "Sales",
        "Timeliness",
        "Transaction date coverage",
        0,
        f"Reporting period: {date_min.date()} to {date_max.date()}."
    )

    print("Sales rows retained:", len(sales))

    return sales


# =========================================================
# 5. INVENTORY DATA CLEANING
# =========================================================

def clean_inventory():
    """Validate and prepare the inventory dataset."""

    print("\nLoading inventory source data...")

    inventory = pd.read_csv(INVENTORY_FILE)

    validate_columns(
        inventory, INVENTORY_REQUIRED, "Inventory"
    )

    original_rows = len(inventory)

    check_exact_duplicates(inventory, "Inventory")
    check_missing_values(inventory, "Inventory")

    inventory = standardise_text(inventory, "Inventory")

    # Preserve the open-ended sentinel as a documented value.
    open_ended = (
        inventory["End Date"].astype(str).str.startswith("9999")
    )

    open_ended_count = int(open_ended.sum())

    start_dates = pd.to_datetime(
        inventory["Start Date"], errors="coerce"
    )

    end_dates = pd.to_datetime(
        inventory["End Date"].where(~open_ended, "2100-01-01"),
        errors="coerce"
    )

    invalid_start = int(start_dates.isna().sum())
    invalid_end = int(end_dates.isna().sum())

    add_audit(
        "Inventory",
        "Validity",
        "Invalid Start Date values",
        invalid_start,
        "Start dates must be valid calendar dates."
    )

    add_audit(
        "Inventory",
        "Validity",
        "Invalid End Date values",
        invalid_end,
        "End dates must be valid or use the documented 9999 sentinel."
    )

    if invalid_start or invalid_end:
        raise ValueError(
            "Inventory contains invalid dates. "
            "Review the source before proceeding."
        )

    reversed_periods = int((end_dates < start_dates).sum())

    add_audit(
        "Inventory",
        "Validity",
        "End Date earlier than Start Date",
        reversed_periods,
        "Inventory validity periods must not end before they start."
    )

    if reversed_periods:
        raise ValueError("Reversed inventory date periods detected.")

    inventory["Start Date"] = start_dates.dt.strftime("%Y-%m-%d")

    # Keep the original open-ended sentinel in the clean table.
    inventory["End Date"] = end_dates.dt.strftime("%Y-%m-%d")
    inventory.loc[open_ended, "End Date"] = "9999-12-31"

    inventory["Is_Open_Ended"] = open_ended

    add_cleaning_log(
        "Inventory",
        "Date standardisation",
        original_rows,
        "Standardised dates; preserved 9999-12-31 and added "
        "Is_Open_Ended indicator.",
        "The sentinel represents open-ended inventory records."
    )

    # Numeric validation
    numeric_columns = [
        "Qty on hand", "Stocks Selling Amount",
        "Cost of Stocks", "Stock Unit Selling Price",
        "Stock Unit Cost Price"
    ]

    for column in numeric_columns:
        converted = pd.to_numeric(
            inventory[column], errors="coerce"
        )

        invalid = int(converted.isna().sum())

        add_audit(
            "Inventory",
            "Validity",
            f"Numeric conversion: {column}",
            invalid,
            "Values must be interpretable as numeric."
        )

        if invalid:
            raise ValueError(
                f"Inventory contains invalid numeric values in {column}."
            )

        inventory[column] = converted

    # Quantity condition
    negative_qty = int((inventory["Qty on hand"] < 0).sum())
    zero_qty = int((inventory["Qty on hand"] == 0).sum())

    add_audit(
        "Inventory",
        "Validity",
        "Negative stock quantities",
        negative_qty,
        "Preserved and flagged for investigation."
    )

    add_audit(
        "Inventory",
        "Completeness",
        "Zero stock quantities",
        zero_qty,
        "Zero is a recorded quantity, not a missing value."
    )

    add_cleaning_log(
        "Inventory",
        "Unusual quantity treatment",
        negative_qty + zero_qty,
        "Preserved zero and negative quantities.",
        "These values may carry operational meaning and should "
        "not be silently deleted."
    )

    # Cost formula check
    expected_cost = (
        inventory["Qty on hand"]
        * inventory["Stock Unit Cost Price"]
    )

    formula_difference = (
        inventory["Cost of Stocks"] - expected_cost
    ).abs()

    formula_mismatches = int((formula_difference > 0.01).sum())

    zero_qty_nonzero_cost = int(
        (
            (inventory["Qty on hand"] == 0)
            & (inventory["Cost of Stocks"].abs() > 0.01)
        ).sum()
    )

    add_audit(
        "Inventory",
        "Accuracy",
        "Cost of Stocks formula mismatch above 0.01",
        formula_mismatches,
        "Compared recorded cost with quantity multiplied by unit cost."
    )

    add_audit(
        "Inventory",
        "Accuracy",
        "Zero quantity with non-zero recorded cost",
        zero_qty_nonzero_cost,
        "Flagged for investigation; recorded values preserved."
    )

    add_cleaning_log(
        "Inventory",
        "Inventory cost validation",
        formula_mismatches,
        "No cost values overwritten; formula discrepancies retained "
        "for review.",
        "The cause of the discrepancies has not been established."
    )

    # Timeliness
    add_audit(
        "Inventory",
        "Timeliness",
        "Inventory reporting cutoff",
        0,
        f"Active inventory will be assessed at {CUTOFF_DATE.date()}."
    )

    print("Inventory rows retained:", len(inventory))
    print("Open-ended records:", open_ended_count)

    return inventory


# =========================================================
# 6. SAVE CLEAN TABLES AND LOGS
# =========================================================

def main():
    if not SALES_FILE.exists():
        raise FileNotFoundError(SALES_FILE)

    if not INVENTORY_FILE.exists():
        raise FileNotFoundError(INVENTORY_FILE)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    clean_sales_table = clean_sales()
    clean_inventory_table = clean_inventory()

    # Final row-count preservation checks
    raw_sales_rows = sum(
        1 for _ in open(SALES_FILE, encoding="utf-8-sig")
    ) - 1

    raw_inventory_rows = sum(
        1 for _ in open(INVENTORY_FILE, encoding="utf-8-sig")
    ) - 1

    assert len(clean_sales_table) == raw_sales_rows
    assert len(clean_inventory_table) == raw_inventory_rows

    clean_sales_table.to_csv(
        OUTPUT_DIR / "clean_sales.csv", index=False
    )

    clean_inventory_table.to_csv(
        OUTPUT_DIR / "clean_inventory.csv", index=False
    )

    pd.DataFrame(cleaning_records).to_csv(
        OUTPUT_DIR / "cleaning_log.csv", index=False
    )

    pd.DataFrame(audit_records).to_csv(
        OUTPUT_DIR / "data_quality_audit.csv", index=False
    )

    print("\nPIPELINE COMPLETED")
    print("------------------")
    print("Sales rows retained:", len(clean_sales_table))
    print("Inventory rows retained:", len(clean_inventory_table))
    print("Cleaning log entries:", len(cleaning_records))
    print("Quality audit checks:", len(audit_records))
    print("Output folder:", OUTPUT_DIR)

def run_cleaning():
    """
    Run the complete cleaning pipeline.

    Returns:
        clean_sales_table: cleaned sales DataFrame
        clean_inventory_table: cleaned inventory DataFrame
        cleaning_log: DataFrame of cleaning actions
        quality_audit: DataFrame of data quality checks
    """

    global audit_records, cleaning_records

    # Reset logs to prevent duplicate entries on repeated runs
    audit_records = []
    cleaning_records = []

    if not SALES_FILE.exists():
        raise FileNotFoundError(SALES_FILE)

    if not INVENTORY_FILE.exists():
        raise FileNotFoundError(INVENTORY_FILE)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    clean_sales_table = clean_sales()
    clean_inventory_table = clean_inventory()

    cleaning_log = pd.DataFrame(cleaning_records)
    quality_audit = pd.DataFrame(audit_records)

    clean_sales_table.to_csv(
        OUTPUT_DIR / "clean_sales.csv", index=False
    )

    clean_inventory_table.to_csv(
        OUTPUT_DIR / "clean_inventory.csv", index=False
    )

    cleaning_log.to_csv(
        OUTPUT_DIR / "cleaning_log.csv", index=False
    )

    quality_audit.to_csv(
        OUTPUT_DIR / "data_quality_audit.csv", index=False
    )

    return (
        clean_sales_table,
        clean_inventory_table,
        cleaning_log,
        quality_audit
    )

if __name__ == "__main__":
    main()

