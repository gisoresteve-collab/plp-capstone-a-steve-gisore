# EXECUTIVE SUMMARY
## Retail Sales Performance and Inventory Management Analysis

**Project:** PLP Capstone 6A – Track A: Business and Operations  
**Stakeholder:** Retail Operations Manager  
**Reporting period:** 1 June 2025 – 24 April 2026

### 1. The Big Idea

Retail businesses need reliable sales and inventory information to make informed decisions about product performance, stock records and operational priorities.

This project analysed transaction-level sales records and stock-on-hand records to identify sales patterns, assess the quality of sales-to-inventory matching, examine returns and highlight inventory valuation exceptions.

The central business question was:

**How can the business use sales and inventory data to improve stock management and sales performance across its stores?**

The analysis used Python for data preparation, exploratory analysis and statistical testing, SQL for structured business queries, Excel for stakeholder reporting and Power BI for interactive visualisation.

### 2. Key Findings

**Sales performance and product concentration**

The dataset contained 125,751 sales records, with reported net sales of 10,482,110.25 monetary units and 131,120 recorded transactions.

Sales were concentrated in a small number of product categories. Scholar Footwear Retro Legend generated 1,920,958.56 (18.33% of net sales), while Scholar Footwear Trailblazer generated 1,909,759.99 (18.22%). Together, these two categories contributed 36.55% of total net sales.

The highest-performing store by recorded net sales was STR-1006, with 485,561.44. The lowest was STR-1344, with 139,220.10. These differences identify areas for further investigation but do not independently establish store efficiency or profitability.

**Monthly sales variation**

Monthly net sales varied considerably during the reporting period. December 2025 recorded the highest monthly net sales at 1,785,534.95. January 2026 recorded 565,272.83, a decrease of 68.34% compared with December.

These changes should be investigated further before attributing them to seasonal demand, promotions, supply constraints or other causes. April 2026 is a partial month, covering records only through 24 April.

**Sales and inventory record matching**

Of the 125,751 sales records, 92,591 (73.63%) matched an inventory record valid for the transaction date. The remaining 33,160 records did not have a valid date-based match.

Of these unmatched records, 30,443 related to product-store pairs present in the inventory dataset but without a valid inventory period covering the sales date. Another 2,717 related to product-store pairs absent from the inventory dataset.

Matching performance varied considerably across product categories, ranging from 44.06% for Femme Footwear Modern Legend to 92.35% for Scholar Footwear Sandals.

**Returns and inventory data quality**

Return records represented 5.96% of sales records. Their recorded value was 733,571.01, equivalent to 6.54% of ordinary sales value. However, all sales records had a missing return-reason field, preventing analysis of the causes of returns.

Inventory validation also identified 8,402 records with zero recorded quantity but non-zero recorded stock cost. These values were retained rather than overwritten and require reconciliation.

**Statistical analysis**

A Spearman rank correlation test across 27 product categories found a positive association between net sales and positive inventory quantities at the reporting-date snapshot (rho = 0.7869, p approximately 0.000001).

This is an exploratory association, not evidence that higher stock quantities cause higher sales or that stock levels were adequate. The sales measure covers approximately eleven months, while inventory represents a single reporting-date snapshot.

### 3. Management Recommendations

1. **Prioritise sales-to-inventory reconciliation.** Investigate the 30,443 unmatched records associated with existing product-store pairs and the 2,717 records with no corresponding pair. A proposed management target is to achieve at least 95% valid matching, subject to data validation and operational feasibility.

2. **Review categories with weaker matching performance.** Prioritise Femme Footwear Modern Legend and Femme Footwear Trailblazer for product-store-date record checks. The objective is to identify gaps in inventory records before drawing conclusions about physical stock shortages.

3. **Improve return-reason recording.** Introduce or enforce completion of return-reason fields. A proposed target is at least 98% completeness, enabling future analysis of return patterns and potential operational causes.

4. **Reconcile inventory valuation exceptions.** Investigate the 8,402 zero-quantity records with non-zero stock costs. Retain an audit trail of corrections and aim to resolve all confirmed exceptions.

5. **Monitor leading product categories and monthly variation.** Review the two leading categories, which contributed 36.55% of net sales, and investigate the December-to-January decline using additional operational information before deciding on interventions.

The proposed percentages are management suggestions for future monitoring, not established historical performance standards.

### 4. Expected Business Impact

Implementing these recommendations could improve the reliability of sales and inventory reporting, strengthen product-store record matching, improve return-data completeness and provide management with better evidence for operational reviews.

The interactive Power BI dashboard allows users to examine monthly sales trends, product category performance and store performance. Its Store filter supports focused analysis of individual stores, while the seven KPI cards retain overall business figures for context.

The project provides a baseline for further investigation and ongoing performance monitoring. It does not establish financial savings, stock availability improvements or increased profitability; these outcomes would need to be measured after management actions are implemented.

### 5. Limitations

- The dataset documentation does not establish the country or currency. Monetary values are therefore reported without assigning a currency.
- Sales records cover 1 June 2025 to 24 April 2026, while the inventory comparison uses a snapshot dated 24 April 2026.
- Only 73.63% of sales records had a valid date-based inventory match.
- Return reasons were missing across all sales records.
- Inventory valuation exceptions require further investigation.
- The statistical test uses 27 aggregated product categories and does not establish causation.
- The available data does not independently establish physical stock availability, stock turnover, store efficiency or profitability.

**Conclusion:** The analysis identifies practical opportunities to improve inventory record reliability, return-data completeness and the monitoring of sales performance. Management should prioritise data reconciliation and further operational investigation before making major stock or store-level decisions.