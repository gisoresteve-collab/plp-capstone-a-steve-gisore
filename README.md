# Retail Sales Performance and Inventory Management Analysis

## Project Overview

**PLP Data Analytics Capstone — Track A: Business and Operations**

This project analyses retail sales transactions and inventory records to identify sales performance patterns, examine inventory-record coverage, and highlight data-quality issues that may affect operational decisions.

The analysis is intended to support a Retail Operations Manager in understanding sales performance across stores and product categories and identifying areas that require further investigation.

## Business Question

How can the business use sales and inventory data to improve stock management and sales performance across its stores?

## Analytical Objectives

The project investigates:

1. Which stores and product categories generate the highest sales?
2. How does sales performance change over the available reporting period?
3. How do inventory quantities and stock values vary across stores and products?
4. What proportion of sales records are returns, and how do returns affect reported sales?
5. What relationship can be established between sales activity and inventory records for the same products and stores?

## Dataset and Source

The project uses the **Retail Transactions and Stocks Data** dataset.

- **Contributor:** Jimmy Smith
- **Publisher:** Mendeley Data
- **Dataset DOI:** [10.17632/27x8mjm8k4.1](https://doi.org/10.17632/27x8mjm8k4.1)
- **Dataset page:** https://data.mendeley.com/datasets/27x8mjm8k4/1
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Access date:** 6 December 2026

The dataset contains two related tables:

| Dataset | Raw records | Raw columns |
|---|---:|---:|
| Sales | 125,751 | 17 |
| Inventory | 284,755 | 18 |
| **Combined** | **410,506** | — |

The data covers 40 stores and 2,326 products. The sales reporting period is 1 June 2025 to 24 April 2026.

The dataset documentation does not establish the country or currency. Monetary values are therefore presented without assuming a particular currency.

## Tools and Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SciPy
- SQLite and SQL
- Jupyter Notebook
- Microsoft Excel
- Microsoft Power BI

## Project Workflow

The project follows the data analytics lifecycle:

1. **Ask:** Define the business problem, stakeholder, analytical questions and intended decisions.
2. **Prepare:** Document the data source, structure, fields, privacy considerations and limitations.
3. **Process:** Audit data quality, clean and validate the datasets, document cleaning decisions and load the prepared tables into SQLite.
4. **Analyse:** Use SQL and Python to investigate sales, returns, inventory records, trends and relationships.
5. **Share:** Present findings through a Power BI dashboard, Excel summary and executive summary.
6. **Act:** Develop practical recommendations and prepare a presentation for stakeholders.

## Key Findings

The analysis identified the following findings:

- Net sales across the reporting period were **10,482,110.25 monetary units**.
- The two leading product categories contributed **36.55%** of net sales.
- The inventory matching rate was **73.63%**, leaving 33,160 sales records without a valid inventory-period match.
- Return records represented **5.96%** of sales records.
- All sales records had missing return-reason values, limiting analysis of why returns occurred.
- A total of **8,402 inventory records** had zero recorded quantity but non-zero recorded cost, requiring reconciliation.
- An exploratory Spearman correlation identified a positive association between category-level net sales and positive inventory quantities at the reporting-date snapshot. This does not establish causation or prove stock adequacy.

## Main Deliverables

| Deliverable | Location |
|---|---|
| Project brief | `reports/project_brief.md` |
| Executive summary (PDF) | `reports/executive_summary.pdf` |
| Executive summary (Markdown) | `reports/executive_summary.md` |
| Power BI dashboard | `reports/retail_sales_inventory_dashboard.pbix` |
| Excel stakeholder summary | `reports/retail_stakeholder_summary.xlsx` |
| | Presentation slides | `reports/Capstone_6A_10_Minute_Presentation.pptx` |
| Rendered HTML analysis report | `reports/retail_sales_inventory_analysis.html` |
| Data documentation | `data/README.md` |
| Cleaning module | `src/cleaning.py` |
| Cleaning script | `src/02_clean_data.py` |
| Cleaning notebook | `notebooks/01_cleaning.ipynb` |
| Exploratory data analysis notebook | `notebooks/02_eda.ipynb` |
| Statistical and business analysis notebook | `notebooks/03_analysis.ipynb` |
| SQLite loading script | `src/03_load_sqlite.py` |
| SQL analysis queries | `sql/queries.sql` |
| SQL execution script | `src/04_run_sql_analysis.py` |
| Sales and inventory comparison | `src/05_sales_inventory_comparison.py` |   

                                                                              
## Reproducing the Analysis

Run all commands from the project root directory.

Install the required Python packages:

    python -m pip install -r requirements.txt

Execute the notebooks in sequence:

    python -m jupyter nbconvert --to notebook --execute --inplace ./notebooks/01_cleaning.ipynb
    python -m jupyter nbconvert --to notebook --execute --inplace ./notebooks/02_eda.ipynb
    python -m jupyter nbconvert --to notebook --execute --inplace ./notebooks/03_analysis.ipynb

To run the supporting SQLite and SQL workflow after cleaning:

    python src/03_load_sqlite.py
    python src/04_run_sql_analysis.py
    python src/05_sales_inventory_comparison.py

The notebooks contain the cleaning, exploratory analysis, statistical analysis and business findings. The supporting scripts provide the database and SQL analysis workflow.

The rendered HTML report is available at:

    reports/retail_sales_inventory_analysis.html

## Important Limitations

- The dataset does not establish the geographical location or currency.
- April 2026 is a partial reporting month, ending on 24 April.
- Sales cover approximately eleven months, while the main category-level inventory comparison uses a snapshot dated 24 April 2026.
- Some sales records cannot be matched to valid inventory periods.
- Return reasons are missing throughout the sales dataset.
- Inventory valuation exceptions require further investigation.
- The analysis identifies associations and patterns but does not establish causal relationships.

Consequently, the results should guide further investigation and operational review rather than be treated as proof of stock shortages, store efficiency or causes of sales changes.

## Conclusion

The project demonstrates how related sales and inventory datasets can be prepared, analysed and communicated using Python, SQL, Excel and Power BI. It highlights important sales patterns and data-quality issues that management should investigate before making stock-management and performance decisions.
## Project Presentation

- Slides: reports/presentation/Capstone_6A_10_Minute_Presentation.pptx
- Recording: https://fathom.video/share/cfwT5wWug9YyUQxoCyDG-ANnyxyS_xua
