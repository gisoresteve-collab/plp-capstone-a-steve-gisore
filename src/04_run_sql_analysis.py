from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent

DB = ROOT / "data" / "processed" / "retail_analysis.db"
SQL_FILE = ROOT / "sql" / "analysis_queries.sql"
OUTPUT_DIR = ROOT / "data" / "processed" / "sql_results"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sql_text = SQL_FILE.read_text(encoding="utf-8-sig")

# Split the file into individual questions.
sections = sql_text.split("-- QUESTION ")

queries = {}

for section in sections[1:]:
    title, _, body = section.partition("\n")
    number = title.split(":")[0].strip()

    if body.strip():
        queries[f"query_{number}"] = body.strip()

with sqlite3.connect(DB) as connection:

    print("SQL ANALYSIS RESULTS")
    print("====================")

    for name, query in queries.items():

        result = pd.read_sql_query(query, connection)

        output_file = OUTPUT_DIR / f"{name}.csv"
        result.to_csv(output_file, index=False)

        print(f"\n{name.upper()}")
        print("Rows returned:", len(result))
        print(result.head(10).to_string(index=False))
        print("Saved:", output_file.name)

print("\nSQL execution completed.")
print("Output folder:", OUTPUT_DIR)
