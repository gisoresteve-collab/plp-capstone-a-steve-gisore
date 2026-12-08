# Dataset Documentation

## 1. Dataset Source

Title: Retail Transactions and Stocks Data
Contributor: Jimmy Smith
Publisher: Mendeley Data
DOI: https://doi.org/10.17632/27x8mjm8k4.1
Dataset page: https://data.mendeley.com/datasets/27x8mjm8k4/1
Licence: Creative Commons Attribution 4.0 International (CC BY 4.0)
Access date: 6 December 2026

## 2. Dataset Files

### Inventory Dataset
File: retail_inventory_ml_apl.csv
Records: 284,755
Columns: 18

### Sales Dataset
File: retail_sales_ml_apl.csv
Records: 125,751
Columns: 17

Combined records: 410,506

## 3. Reporting Period

Both datasets cover the period from 1 June 2025 to 24 April 2026.

The inventory dataset contains Start Date and End Date fields. Some records use 9999-12-31 as an open-ended end date.

## 4. Main Fields

### Inventory Table
Includes:
- Start Date and End Date
- Stock Status
- Supplier
- Product No and Product Description
- Product Division, Category, Subcategory and Segment
- Store and Store Type
- Sales Channel
- Qty on hand
- Stocks Selling Amount
- Cost of Stocks
- Stock Unit Selling Price
- Stock Unit Cost Price

### Sales Table
Includes:
- Transaction Date
- Sales Type
- Is Return
- Reason of Return
- Supplier
- Product No and Product Description
- Product Division, Category, Subcategory and Segment
- Store
- Sales Channel
- Qty Sold
- Sales Amount
- Cogs
- Number of Transactions

## 5. Table Relationship

The two datasets share:
- Product No
- Store

These fields will be used to investigate the relationship between sales and inventory.

The initial product-store combination matching rate was 94.87%.

The sales record grain was validated using Transaction Date,
Product No, Store, Sales Type, Is Return and Sales Channel.
These fields produced 125,751 unique combinations.

The inventory dataset contains product-store inventory records
with validity periods defined by Start Date and End Date.

The relationship was validated using Product No, Store and
the inventory validity period. The date-valid matching rate
was 73.63%.

## 6. Initial Data Quality Findings

- No exact duplicate rows were detected in either file.
- No invalid dates were detected in the initial date checks.
- All 125,751 sales records have a missing Reason of Return value.
- There are 7,491 records marked as returns.
- Negative sales quantities and amounts are associated with return records.
- Inventory contains negative and zero stock quantities.
- Inventory cost values require further investigation, particularly records with zero quantity and non-zero Cost of Stocks.
- The initial inventory period overlap check detected no overlaps.

## 7. Privacy, Ethics and Responsible Data Use

The project applies data minimisation, responsible data handling and privacy-conscious reporting principles, with reference to the Kenya Data Protection Act, 2019.

The available dataset description does not establish the geographical location of the retail business. The Act is referenced as a responsible data-handling framework and not as a claim that the source business is located in Kenya or that the dataset is necessarily subject to Kenyan jurisdiction.

### Personal and potentially sensitive information

The documented dataset fields include product identifiers, store identifiers, supplier information, transaction dates, sales values and inventory information.

No customer names, telephone numbers, email addresses, national identification numbers or other direct customer identifiers have been identified in the documented fields.

Store, product and supplier identifiers are retained only where necessary for the business analysis. They are not treated as customer identities.

### Data minimisation and protection

- Only fields necessary for the stated analytical objectives are used.
- Original source files are preserved separately from processed files.
- No additional personal customer information is introduced.
- Raw source data is not unnecessarily reproduced in published reports.
- Public-facing findings use aggregated store, product-category and monthly results.
- Individual customer identities cannot be inferred from the documented analysis fields because no direct customer identifiers are included.
- Project files should be stored securely and access restricted to authorised users.

### Responsible interpretation

The analysis does not attempt to identify individual customers, suppliers or employees.

Findings are presented at aggregated business levels, and data-quality exceptions are reported without assuming misconduct or assigning blame.

The project aims to support responsible operational decisions while recognising the limitations of the supplied dataset.

## 8. Important Limitations

- Return reasons cannot be analysed because no return reasons are populated.
- The cause of unusual inventory cost values has not been established.
- The exact grain of each dataset must be confirmed before aggregation.
- The date-based relationship between sales and inventory must be validated before drawing conclusions about stock availability.

## 9. Data Handling

Original files are stored in data/raw/.
Processed and cleaned files will be stored in data/processed/.

Cleaning procedures, assumptions and exclusions will be documented and reproducible.

## 10. Sales Record Grain

The sales dataset contains 125,751 rows and 131,120 recorded transactions according to the Number of Transactions field.

The selected combination of Transaction Date, Product No, Store, Sales Type, Is Return and Sales Channel produced 125,751 unique combinations.

No repeated combinations were detected using these fields.

Ordinary sales:
- 118,260 records
- 123,593 recorded transactions

Returns:
- 7,491 records
- 7,527 recorded transactions

The Number of Transactions field must be used when calculating recorded transaction volume. Row counts and transaction counts will be reported separately.

The exact business definition of a transaction is not established by the available dataset documentation.

## 11. Date-Based Sales-to-Inventory Relationship Validation

A date-based validation was conducted to determine whether each sales record
could be matched to an inventory record for the same Product No and Store,
where the sales Transaction Date fell between the inventory Start Date and
End Date, inclusive.

Results:
- Total sales records: 125,751
- Sales records with a valid inventory match: 92,591
- Sales records without a valid inventory match: 33,160
- Date-valid match rate: 73.63%
- Date-valid unmatched rate: 26.37%

The validation confirms that the two datasets can be related using product,
store, and reporting dates. However, not every sales record has corresponding
date-valid inventory coverage.

Unmatched records will be investigated before any decisions are made about
joining, filtering, or excluding records. They will not automatically be
classified as data errors.


## 12. Classification of Unmatched Sales Records

The 33,160 sales records without date-valid inventory matches were
investigated and classified into two groups.

Results:
- Valid inventory matches: 92,591 (73.63%)
- Product-store combinations absent from inventory: 2,717 (2.16%)
- Product-store combinations present but without valid date coverage:
  30,443 (24.21%)
- Total unmatched records: 33,160 (26.37%)

The two unmatched categories reconcile exactly to the total unmatched
sales records.

Interpretation:
Most unmatched records involve product-store combinations that exist
in inventory but do not have an inventory validity period covering the
sales transaction date.

These records will be retained in the sales dataset. Inventory-linked
analysis will distinguish matched records from unmatched records rather
than silently dropping unmatched sales.


## 13. Monthly Distribution of Inventory Date Gaps

The 30,443 sales records whose product-store combinations existed in
inventory but lacked a valid inventory period on the transaction date
were analysed by transaction month.

The gaps occurred throughout the reporting period:
- First gap date: 2025-06-01
- Last gap date: 2026-04-24
- Highest monthly count: December 2025 (5,075 records)
- Lowest monthly count: June 2025 (1,061 records)

Monthly counts:
- June 2025: 1,061
- July 2025: 1,571
- August 2025: 3,505
- September 2025: 2,324
- October 2025: 2,297
- November 2025: 2,350
- December 2025: 5,075
- January 2026: 2,446
- February 2026: 3,531
- March 2026: 4,267
- April 2026: 2,016

The monthly counts reconcile to 30,443 records.

The gaps are distributed across the reporting period rather than being
limited to a single boundary month. Monthly match rates will be calculated
separately because monthly sales volumes differ.


## 14. Monthly Inventory Matching Rates

Monthly matching rates were calculated using all sales records, including
records whose product-store combinations were absent from inventory.

| Month | Sales Records | Matched Records | Unmatched Records | Match Rate |
|---|---:|---:|---:|---:|
| 2025-06 | 8,328 | 6,576 | 1,752 | 78.96% |
| 2025-07 | 10,120 | 8,028 | 2,092 | 79.33% |
| 2025-08 | 18,517 | 14,406 | 4,111 | 77.80% |
| 2025-09 | 10,499 | 7,898 | 2,601 | 75.23% |
| 2025-10 | 9,750 | 7,293 | 2,457 | 74.80% |
| 2025-11 | 10,118 | 7,664 | 2,454 | 75.75% |
| 2025-12 | 19,798 | 14,540 | 5,258 | 73.44% |
| 2026-01 | 7,955 | 5,436 | 2,519 | 68.33% |
| 2026-02 | 10,944 | 7,347 | 3,597 | 67.13% |
| 2026-03 | 12,902 | 8,609 | 4,293 | 66.73% |
| 2026-04 | 6,820 | 4,794 | 2,026 | 70.29% |

Overall:
- Total sales records: 125,751
- Matched records: 92,591
- Unmatched records: 33,160
- Overall match rate: 73.63%

The highest monthly match rate was July 2025 at 79.33%.
The lowest was March 2026 at 66.73%.

The results show a decline in inventory matching coverage during the
reporting period, followed by a partial improvement in April 2026.
This is an observed data pattern and does not independently establish
the cause of the decline.

Note: Monthly unmatched counts include both absent product-store pairs
and existing pairs without valid inventory date coverage. They therefore
differ from the date-gap-only monthly counts in Section 13.


## 15. Store-Level Inventory Matching Analysis

Date-valid inventory matching was evaluated across all 40 stores.

Overall:
- Stores evaluated: 40
- Total sales records: 125,751
- Matched sales records: 92,591
- Overall match rate: 73.63%

Lowest matching coverage:
- STR-1335: 68.49%
- STR-1105: 68.66%
- STR-1344: 69.64%
- STR-1255: 69.78%
- STR-1369: 70.54%
- STR-1082: 70.64%
- STR-1353: 70.66%
- STR-1237: 70.70%
- STR-1149: 70.77%
- STR-1219: 70.98%

Highest matching coverage:
- STR-1006: 77.85%
- STR-1229: 77.82%
- STR-1080: 76.89%
- STR-1010: 75.75%
- STR-1198: 75.60%
- STR-1305: 75.52%
- STR-1222: 75.45%
- STR-1203: 75.19%
- STR-1075: 75.17%
- STR-1038: 75.12%

The lowest store matching rate was 68.49%, while the highest was
77.85%, a difference of 9.36 percentage points.

These results identify variation in inventory-record coverage across
stores. They do not independently measure physical stock accuracy or
store management performance.


## 16. Product-category inventory matching coverage

A category-level validation was conducted to determine how frequently sales records could be matched to an inventory record for the same product and store, with the transaction date falling within the inventory record's validity period.

The analysis covered 27 product categories and reconciled to all 125,751 sales records. A total of 92,591 records matched, consistent with the overall matching rate of 73.63%.

### Lowest matching coverage

| Product Category | Sales Records | Matched Records | Unmatched Records | Match Rate |
|---|---:|---:|---:|---:|
| Femme Footwear Modern Legend | 429 | 189 | 240 | 44.06% |
| Junior Apparel Outer Shells | 150 | 77 | 73 | 51.33% |
| Junior Apparel Miscellany | 198 | 109 | 89 | 55.05% |
| Femme Footwear Trailblazer | 14,368 | 8,375 | 5,993 | 58.29% |
| Junior Apparel Gift Bundles | 1,221 | 718 | 503 | 58.80% |

### Highest matching coverage

| Product Category | Sales Records | Matched Records | Unmatched Records | Match Rate |
|---|---:|---:|---:|---:|
| Scholar Footwear Sandals | 2,091 | 1,931 | 160 | 92.35% |
| Scholar Footwear Flight Classic | 9,346 | 8,482 | 864 | 90.76% |
| Scholar Footwear Hardcourt | 816 | 677 | 139 | 82.97% |
| Scholar Footwear Boot Collection | 6,486 | 5,368 | 1,118 | 82.76% |
| Scholar Footwear Court Casual | 10,547 | 8,445 | 2,102 | 80.07% |

### Interpretation

Inventory matching coverage varies considerably across product categories. The highest observed rate was 92.35% for Scholar Footwear Sandals, while the lowest was 44.06% for Femme Footwear Modern Legend. This represents a difference of 48.29 percentage points.

Categories with lower matching coverage may require further investigation into inventory-period records and sales-to-inventory reconciliation.

These results measure the availability of a valid matching inventory record, not physical stock accuracy or operational performance. They do not establish why records fail to match.

### Reconciliation checks

- Product categories analysed: 27
- Total sales records: 125,751
- Total matched records: 92,591
- Overall matching rate: 73.63%
- Category totals reconcile to the complete sales dataset.


## 17. Sales returns and their impact on reported sales

The sales dataset was analysed by return status to quantify the number of returns, their recorded transaction volume, and their effect on sales value.

### Sales and returns summary

| Measure | Ordinary Sales | Returns |
|---|---:|---:|
| Sales records | 118,260 | 7,491 |
| Recorded transactions | 123,593 | 7,527 |
| Quantity sold | 124,542 | -7,547 |
| Sales amount | 11,215,681.26 | -733,571.01 |
| Cost of goods sold | 6,255,527.00 | -407,775.70 |

### Key findings

- Total sales records: 125,751.
- Return records: 7,491.
- Return record rate: 5.96%.
- Total recorded transactions: 131,120.
- Ordinary sales amount: 11,215,681.26.
- Absolute return value: 733,571.01.
- Net sales amount after returns: 10,482,110.25.
- Return value represents approximately 6.54% of ordinary sales value.
- Returns account for 5.74% of recorded transaction volume.

### Interpretation

Returns reduce the reported sales amount from 11,215,681.26 to 10,482,110.25. The return value is approximately 6.54% of ordinary sales value.

The negative quantities, sales amounts and costs on return records are consistent with the dataset's return accounting convention. They should not automatically be treated as data errors.

### Data limitations

The `Reason of Return` field is missing for all 125,751 sales records, including all 7,491 return records. Consequently, the analysis cannot establish the reasons for returns or identify their underlying causes.

The return record rate and return transaction share use different denominators. Sales records are not equivalent to recorded transactions, because the `Number of Transactions` field can exceed one per row.


## 18. Store-level sales performance

Sales performance was aggregated across the 40 stores using ordinary sales value, return value, net sales and recorded transaction volume.

### Top 10 stores by net sales

| Store | Sales Records | Ordinary Sales | Return Value | Net Sales | Transactions | Sales Share |
|---|---:|---:|---:|---:|---:|---:|
| STR-1006 | 5,904 | 514,665.31 | 29,103.87 | 485,561.44 | 6,165 | 4.63% |
| STR-1229 | 3,994 | 421,816.78 | 22,120.30 | 399,696.48 | 4,228 | 3.81% |
| STR-1080 | 3,639 | 397,726.93 | 26,449.90 | 371,277.03 | 3,935 | 3.54% |
| STR-1194 | 4,323 | 371,141.00 | 24,749.47 | 346,391.53 | 4,512 | 3.30% |
| STR-1010 | 4,916 | 367,377.27 | 23,940.43 | 343,436.84 | 5,039 | 3.28% |
| STR-1235 | 3,186 | 355,329.03 | 19,990.32 | 335,338.71 | 3,445 | 3.20% |
| STR-1148 | 4,705 | 355,117.19 | 22,721.14 | 332,396.05 | 4,895 | 3.17% |
| STR-1094 | 4,300 | 357,872.77 | 25,767.81 | 332,104.96 | 4,522 | 3.17% |
| STR-1222 | 3,446 | 350,162.99 | 20,974.89 | 329,188.10 | 3,590 | 3.14% |
| STR-1044 | 4,179 | 349,496.20 | 21,029.84 | 328,466.36 | 4,353 | 3.13% |

### Bottom 10 stores by net sales

| Store | Sales Records | Ordinary Sales | Return Value | Net Sales | Transactions | Sales Share |
|---|---:|---:|---:|---:|---:|---:|
| STR-1344 | 1,617 | 151,419.19 | 12,199.09 | 139,220.10 | 1,666 | 1.33% |
| STR-1105 | 1,589 | 150,426.52 | 10,979.41 | 139,447.11 | 1,630 | 1.33% |
| STR-1308 | 2,312 | 153,242.36 | 10,986.32 | 142,256.04 | 2,394 | 1.36% |
| STR-1234 | 1,625 | 160,987.91 | 10,545.70 | 150,442.21 | 1,680 | 1.44% |
| STR-1369 | 1,680 | 164,286.68 | 13,730.33 | 150,556.35 | 1,748 | 1.44% |
| STR-1353 | 1,653 | 166,292.28 | 8,999.24 | 157,293.04 | 1,730 | 1.50% |
| STR-1335 | 1,901 | 184,508.14 | 12,502.65 | 172,005.49 | 1,963 | 1.64% |
| STR-1237 | 2,672 | 202,168.36 | 10,277.96 | 191,890.40 | 2,753 | 1.83% |
| STR-1149 | 2,145 | 207,038.80 | 15,101.50 | 191,937.30 | 2,235 | 1.83% |
| STR-1255 | 2,594 | 204,944.20 | 11,299.55 | 193,644.65 | 2,662 | 1.85% |

### Interpretation

STR-1006 recorded the highest net sales at 485,561.44, representing 4.63% of total net sales. STR-1344 recorded the lowest at 139,220.10, representing 1.33%.

The highest store's net sales were approximately 3.49 times the lowest store's net sales.

These comparisons describe sales value and transaction volume. They do not establish differences in store efficiency or management performance because store size, operating costs, foot traffic and opening hours are not available.

### Reconciliation checks

- Stores analysed: 40
- Total sales records: 125,751
- Total recorded transactions: 131,120
- Total net sales: 10,482,110.25


## 19. Product-category sales performance

Sales records were aggregated across the 27 product categories to identify the categories contributing the most and least to net sales.

### Top 10 categories by net sales

| Product Category | Sales Records | Ordinary Sales | Return Value | Net Sales | Sales Share |
|---|---:|---:|---:|---:|---:|
| Scholar Footwear Retro Legend | 11,136 | 2,024,228.38 | 103,269.82 | 1,920,958.56 | 18.33% |
| Scholar Footwear Trailblazer | 22,647 | 2,031,905.56 | 122,145.57 | 1,909,759.99 | 18.22% |
| Femme Footwear Trailblazer | 14,368 | 1,353,863.78 | 115,073.13 | 1,238,790.65 | 11.82% |
| Scholar Footwear Modern Legend | 12,010 | 1,142,214.05 | 79,567.13 | 1,062,646.92 | 10.14% |
| Scholar Footwear Flight Classic | 9,346 | 809,746.58 | 42,448.25 | 767,298.33 | 7.32% |
| Scholar Footwear Court Casual | 10,547 | 752,302.19 | 49,916.29 | 702,385.90 | 6.70% |
| Scholar Footwear Boot Collection | 6,486 | 706,998.59 | 46,845.74 | 660,152.85 | 6.30% |
| Femme Footwear Court Casual | 8,269 | 701,073.27 | 53,252.90 | 647,820.37 | 6.18% |
| Femme Footwear Boot Collection | 2,827 | 345,889.72 | 41,259.10 | 304,630.62 | 2.91% |
| Femme Footwear Flight Classic | 3,015 | 323,152.56 | 19,657.30 | 303,495.26 | 2.90% |

### Bottom 10 categories by net sales

| Product Category | Sales Records | Ordinary Sales | Return Value | Net Sales | Sales Share |
|---|---:|---:|---:|---:|---:|
| Junior Apparel Light Shells | 190 | 6,473.59 | 387.40 | 6,086.19 | 0.06% |
| Junior Apparel Miscellany | 198 | 8,177.15 | 423.44 | 7,753.71 | 0.07% |
| Junior Apparel Outer Shells | 150 | 12,370.59 | 604.97 | 11,765.62 | 0.11% |
| Junior Apparel Trousers | 906 | 17,286.65 | 967.12 | 16,319.53 | 0.16% |
| Junior Apparel Denim Classics | 685 | 18,478.74 | 547.33 | 17,931.41 | 0.17% |
| Junior Apparel Crop Pants | 1,569 | 32,091.02 | 1,148.51 | 30,942.51 | 0.30% |
| Junior Apparel Gift Bundles | 1,221 | 34,564.68 | 854.30 | 33,710.38 | 0.32% |
| Scholar Footwear Canvas Styles | 769 | 41,261.99 | 2,181.73 | 39,080.26 | 0.37% |
| Femme Footwear Modern Legend | 429 | 42,666.52 | 2,863.89 | 39,802.63 | 0.38% |
| Junior Apparel Printed Tees | 3,523 | 40,754.51 | 826.43 | 39,928.08 | 0.38% |

### Interpretation

Scholar Footwear Retro Legend generated the highest net sales at 1,920,958.56, representing 18.33% of total net sales. Scholar Footwear Trailblazer followed closely at 18.22%.

Together, these two categories contributed 36.55% of net sales.

Junior Apparel Light Shells recorded the lowest net sales at 6,086.19, representing 0.06%.

Lower sales contribution alone is not sufficient evidence that a category should be discontinued. Further analysis of profitability, inventory availability, pricing and demand would be needed before making assortment decisions.

### Reconciliation checks

- Product categories analysed: 27
- Total sales records: 125,751
- Total recorded transactions: 131,120
- Total net sales: 10,482,110.25


## 20. Monthly sales performance and trends

Sales performance was aggregated by calendar month using ordinary sales, return value, net sales and recorded transaction volume.

### Monthly sales summary

| Month | Sales Records | Ordinary Sales | Return Value | Net Sales | Recorded Transactions | MoM Change |
|---|---:|---:|---:|---:|---:|---:|
| 2025-06 | 8,328 | 753,385.71 | 46,702.27 | 706,683.44 | 8,593 | - |
| 2025-07 | 10,120 | 909,936.86 | 54,365.31 | 855,571.55 | 10,567 | 21.07% |
| 2025-08 | 18,517 | 1,615,531.95 | 80,414.74 | 1,535,117.21 | 19,136 | 79.43% |
| 2025-09 | 10,499 | 921,709.59 | 61,252.36 | 860,457.23 | 10,916 | -43.95% |
| 2025-10 | 9,750 | 875,543.70 | 54,277.62 | 821,266.08 | 10,173 | -4.55% |
| 2025-11 | 10,118 | 926,493.24 | 54,546.90 | 871,946.34 | 10,571 | 6.17% |
| 2025-12 | 19,798 | 1,921,348.28 | 135,813.33 | 1,785,534.95 | 21,358 | 104.78% |
| 2026-01 | 7,955 | 639,690.80 | 74,417.97 | 565,272.83 | 8,097 | -68.34% |
| 2026-02 | 10,944 | 1,111,204.92 | 72,237.06 | 1,038,967.86 | 11,495 | 83.80% |
| 2026-03 | 12,902 | 999,855.76 | 65,661.28 | 934,194.48 | 13,198 | -10.08% |
| 2026-04 | 6,820 | 540,980.45 | 33,882.17 | 507,098.28 | 7,016 | -45.72% |

### Key findings

- Reporting period: June 2025 to April 2026.
- Number of reporting months: 11.
- Highest net sales: December 2025, at 1,785,534.95.
- Lowest net sales: April 2026, at 507,098.28.
- Largest positive month-on-month change: December 2025, at 104.78%.
- Largest negative month-on-month change: January 2026, at -68.34%.

### Interpretation

Monthly net sales varied considerably throughout the reporting period. December 2025 recorded the highest net sales, while April 2026 recorded the lowest.

The substantial December increase was followed by a sharp January decline and a partial recovery in February. These movements identify periods that warrant further investigation, but the available analysis does not establish their causes.

April 2026 should also be interpreted cautiously because the dataset ends on 24 April 2026. It is not a complete calendar month and should not be compared directly with complete months without accounting for the shorter reporting period.

### Reconciliation checks

- Months analysed: 11
- Total sales records: 125,751
- Total recorded transactions: 131,120
- Total net sales: 10,482,110.25


## 21. Store-level inventory position

Inventory records were aggregated across the 40 stores to compare recorded inventory quantities, product coverage, reported selling values and reported stock costs.

### Top 10 stores by reported stock cost

| Store | Inventory Records | Unique Products | Total Quantity | Reported Stock Cost |
|---|---:|---:|---:|---:|
| STR-1006 | 11,142 | 1,978 | 28,771 | 1,319,815.28 |
| STR-1229 | 7,913 | 1,401 | 19,274 | 1,087,974.83 |
| STR-1198 | 11,582 | 2,007 | 31,392 | 1,045,904.99 |
| STR-1010 | 9,992 | 2,010 | 24,374 | 1,033,462.30 |
| STR-1044 | 9,241 | 1,931 | 21,895 | 998,888.99 |
| STR-1094 | 8,663 | 1,743 | 20,778 | 982,142.55 |
| STR-1222 | 8,269 | 1,819 | 18,730 | 981,585.27 |
| STR-1109 | 8,908 | 1,893 | 21,385 | 959,684.06 |
| STR-1148 | 8,796 | 1,843 | 21,156 | 932,555.82 |
| STR-1080 | 7,037 | 1,324 | 16,466 | 916,544.92 |

### Bottom 10 stores by reported stock cost

| Store | Inventory Records | Unique Products | Total Quantity | Reported Stock Cost |
|---|---:|---:|---:|---:|
| STR-1105 | 4,592 | 1,161 | 8,585 | 473,065.52 |
| STR-1344 | 4,816 | 1,194 | 9,369 | 519,585.59 |
| STR-1234 | 4,662 | 1,146 | 10,169 | 556,996.65 |
| STR-1369 | 4,802 | 1,116 | 10,339 | 565,318.88 |
| STR-1353 | 4,806 | 1,198 | 10,336 | 567,281.58 |
| STR-1335 | 4,996 | 1,221 | 10,321 | 568,219.73 |
| STR-1149 | 5,026 | 1,164 | 10,744 | 588,747.63 |
| STR-1082 | 5,497 | 1,221 | 11,437 | 613,468.75 |
| STR-1255 | 7,051 | 1,735 | 14,047 | 629,289.67 |
| STR-1237 | 6,804 | 1,708 | 14,859 | 645,891.26 |

### Overall inventory summary

- Inventory records: 284,755.
- Stores analysed: 40.
- Products represented across the dataset: 2,326.
- Total recorded quantity: 653,407.
- Reported stock selling value: 63,896,905.11.
- Reported stock cost: 31,620,976.61.
- Negative quantity records: 1,380.
- Zero quantity records: 13,869.

### Interpretation and limitations

STR-1006 had the highest reported stock cost, while STR-1105 had the lowest.

These comparisons describe recorded inventory values and quantities. They do not independently establish store efficiency, stock availability or physical inventory accuracy.

The reported stock cost requires further validation because some zero-quantity records contain non-zero cost values. The reported total should therefore be treated as an initial dataset figure rather than a fully validated stock valuation.

### Reconciliation checks

- Stores analysed: 40.
- Inventory records: 284,755.
- Total quantity: 653,407.
- Reported stock selling value: 63,896,905.11.
- Reported stock cost: 31,620,976.61.


## 22. Product-category inventory analysis

Inventory records were grouped by Product Category to compare record counts, unique products, total quantities, reported stock selling values and reported stock costs.

### Top 10 categories by reported stock cost

| Product Category | Inventory Records | Unique Products | Total Quantity | Reported Stock Cost |
|---|---:|---:|---:|---:|
| Scholar Footwear Flight Classic | 21,880 | 61 | 93,128 | 4,277,997.67 |
| Scholar Footwear Trailblazer | 45,340 | 275 | 82,519 | 3,998,935.53 |
| Scholar Footwear Retro Legend | 20,256 | 160 | 48,268 | 3,870,161.03 |
| Femme Footwear Trailblazer | 36,368 | 367 | 53,303 | 3,615,506.18 |
| Scholar Footwear Modern Legend | 25,975 | 179 | 51,891 | 3,194,923.36 |
| Scholar Footwear Court Casual | 22,178 | 107 | 65,997 | 2,916,101.12 |
| Femme Footwear Court Casual | 24,802 | 179 | 44,647 | 2,515,196.17 |
| Scholar Footwear Boot Collection | 14,142 | 44 | 47,890 | 2,399,016.04 |
| Femme Footwear Boot Collection | 7,340 | 66 | 17,240 | 1,090,851.73 |
| Femme Footwear Flight Classic | 8,414 | 51 | 16,309 | 960,624.27 |

### Bottom 10 categories by reported stock cost

| Product Category | Inventory Records | Unique Products | Total Quantity | Reported Stock Cost |
|---|---:|---:|---:|---:|
| Junior Apparel Miscellany | 531 | 13 | 1,058 | 21,447.80 |
| Junior Apparel Outer Shells | 364 | 9 | 651 | 29,205.40 |
| Junior Apparel Light Shells | 440 | 11 | 949 | 32,180.06 |
| Junior Apparel Denim Classics | 1,240 | 36 | 2,647 | 45,902.50 |
| Junior Apparel Trousers | 2,573 | 37 | 5,435 | 74,979.36 |
| Junior Apparel Crop Pants | 3,134 | 63 | 6,673 | 80,738.47 |
| Scholar Footwear Canvas Styles | 1,779 | 10 | 3,711 | 94,965.82 |
| Junior Apparel Gift Bundles | 2,938 | 53 | 5,820 | 97,075.63 |
| Femme Footwear Modern Legend | 1,226 | 20 | 1,651 | 104,837.37 |
| Junior Apparel Printed Tees | 6,859 | 81 | 20,412 | 134,512.32 |

### Stock status distribution

| Stock Status | Records | Percentage |
|---|---:|---:|
| Full Price | 261,899 | 91.97% |
| Markdown Tier 1 | 12,091 | 4.25% |
| Markdown Tier 2 | 6,937 | 2.44% |
| Clearance | 3,798 | 1.33% |
| Promo | 30 | 0.01% |
| **Total** | **284,755** | **100.00%** |

### Interpretation

Scholar Footwear Flight Classic had the highest reported stock cost, while Junior Apparel Miscellany had the lowest.

The three highest-cost categories together represented approximately 38.41% of total reported stock cost. This indicates that reported inventory cost is concentrated in a relatively small group of product categories.

Full Price accounted for 91.97% of inventory records. Markdown Tier 1 and Tier 2, Clearance and Promo accounted for the remaining records.

Stock status varied across categories. For example, Junior Apparel Printed Tees had 2,729 Markdown Tier 1 records and 2,730 Full Price records.

These findings describe the dataset's recorded inventory classifications and values. They do not establish product demand, stock ageing, profitability or the reasons for markdown decisions.

Reported stock cost remains subject to the previously identified zero-quantity cost anomalies and should not be treated as a fully validated stock valuation.

### Reconciliation checks

- Product categories analysed: 27.
- Inventory records: 284,755.
- Category record total: 284,755.
- Total quantity: 653,407.
- Reported stock cost: 31,620,976.61.
- Stock status record total: 284,755.


## 23. Inventory quantity-condition and cost validation

Inventory records were classified into three groups using the Qty on hand field:

- Negative quantity: quantity below zero.
- Zero quantity: quantity equal to zero.
- Positive quantity: quantity above zero.

### Inventory records by quantity condition

| Quantity Condition | Records | Total Quantity | Reported Selling Value | Reported Stock Cost |
|---|---:|---:|---:|---:|
| Negative | 1,380 | -1,767 | -124,500.18 | -65,343.21 |
| Zero | 13,869 | 0 | 0.00 | -577.06 |
| Positive | 269,506 | 655,174 | 64,021,405.29 | 31,686,896.88 |
| **Total** | **284,755** | **653,407** | **63,896,905.11** | **31,620,976.61** |

### Stock cost formula validation

The recorded stock cost was compared with the expected amount calculated from quantity on hand multiplied by stock unit cost price.

A tolerance of 0.01 was used to account for minor rounding differences.

| Quantity Condition | Records | Formula Mismatches |
|---|---:|---:|
| Negative | 1,380 | 0 |
| Zero | 13,869 | 8,402 |
| Positive | 269,506 | 0 |
| **Total** | **284,755** | **8,402** |

### Zero-quantity cost issue

Further checks established:

- Zero-quantity records: 13,869.
- Zero-quantity records with non-zero reported stock cost: 13,507.
- Zero-quantity records that fail the expected cost formula: 8,402.
- Total reported stock cost among zero-quantity records: -577.06.

The count of records with non-zero cost is not the same as the count of formula mismatches. Both measures are retained because they describe different data-quality conditions.

### Interpretation and treatment

All positive-quantity and negative-quantity records matched the expected stock-cost formula within the specified tolerance.

The positive-quantity records therefore provide a formula-consistent basis for a provisional stock-cost estimate of 31,686,896.88.

Negative-quantity records have a combined reported stock cost of -65,343.21. They are retained separately because their operational meaning has not been established.

Zero-quantity records are excluded from the provisional positive-stock valuation because their recorded cost values do not consistently agree with the quantity-based formula.

These checks establish arithmetic consistency, not independent confirmation of actual physical stock or accounting valuation.

### Reconciliation

- Positive, zero and negative quantity records: 284,755.
- Total quantity: 653,407.
- Total reported stock cost: 31,620,976.61.
- Positive-quantity reported stock cost: 31,686,896.88.
- Zero-quantity reported stock cost: -577.06.
- Negative-quantity reported stock cost: -65,343.21.
- Formula mismatches: 8,402.


## 24. Provisional positive-stock valuation by store

To reduce the effect of zero-quantity cost anomalies, inventory was grouped by store and positive-quantity records were analysed separately.

The provisional positive-stock cost uses the reported Cost of Stocks for records where Qty on hand is greater than zero. These records matched the quantity multiplied by unit-cost formula within the 0.01 tolerance.

### Top 10 stores by provisional positive-stock cost

| Store | Positive Stock Records | Positive Quantity | Provisional Stock Cost |
|---|---:|---:|---:|
| STR-1006 | 10,461 | 28,837 | 1,322,064.76 |
| STR-1229 | 7,379 | 19,298 | 1,089,454.09 |
| STR-1198 | 11,037 | 31,507 | 1,049,731.95 |
| STR-1010 | 9,508 | 24,452 | 1,035,501.88 |
| STR-1044 | 8,769 | 21,975 | 1,001,525.71 |
| STR-1094 | 8,239 | 20,820 | 983,600.99 |
| STR-1222 | 7,797 | 18,812 | 983,401.36 |
| STR-1109 | 8,572 | 21,423 | 960,820.81 |
| STR-1148 | 8,287 | 21,219 | 934,006.88 |
| STR-1235 | 6,142 | 15,924 | 918,937.77 |

### Bottom 10 stores by provisional positive-stock cost

| Store | Positive Stock Records | Positive Quantity | Provisional Stock Cost |
|---|---:|---:|---:|
| STR-1105 | 4,295 | 8,599 | 473,913.47 |
| STR-1344 | 4,578 | 9,387 | 520,353.94 |
| STR-1234 | 4,444 | 10,184 | 557,745.26 |
| STR-1369 | 4,569 | 10,349 | 565,823.22 |
| STR-1353 | 4,583 | 10,348 | 567,795.28 |
| STR-1335 | 4,697 | 10,333 | 568,636.22 |
| STR-1149 | 4,734 | 10,792 | 589,906.98 |
| STR-1082 | 5,176 | 11,469 | 615,140.28 |
| STR-1255 | 6,747 | 14,142 | 633,196.61 |
| STR-1237 | 6,549 | 14,897 | 648,155.19 |

### Overall reconciliation

- Stores analysed: 40.
- Total inventory records: 284,755.
- Positive-quantity records: 269,506.
- Total positive quantity: 655,174.
- Provisional positive-stock cost: 31,686,896.88.
- Zero-quantity records: 13,869.
- Negative-quantity records: 1,380.
- Negative-quantity stock cost: -65,343.21.
- Sum of store-level provisional positive-stock costs: 31,686,896.88.

### Interpretation and limitations

STR-1006 had the highest provisional positive-stock cost, while STR-1105 had the lowest.

The difference reflects recorded positive stock quantities and their associated unit costs. It should not be interpreted as a measure of store efficiency, sales potential or profitability.

Zero-quantity and negative-quantity records remain separately identified and are not included in the provisional positive-stock valuation.

This is a formula-consistent estimate based on the supplied dataset, not an independently verified physical stock valuation.


## 25. Provisional positive-stock valuation by product category

Product categories were compared using positive-quantity inventory records only. The provisional stock cost was calculated by summing the reported Cost of Stocks for records where Qty on hand was greater than zero.

### Top 10 categories by provisional positive-stock cost

| Product Category | Positive Stock Records | Positive Quantity | Provisional Stock Cost |
|---|---:|---:|---:|
| Scholar Footwear Flight Classic | 21,212 | 93,170 | 4,279,842.09 |
| Scholar Footwear Trailblazer | 41,411 | 82,632 | 4,004,757.53 |
| Scholar Footwear Retro Legend | 19,080 | 48,384 | 3,878,656.49 |
| Femme Footwear Trailblazer | 34,664 | 53,456 | 3,625,444.94 |
| Scholar Footwear Modern Legend | 24,439 | 51,995 | 3,201,740.70 |
| Scholar Footwear Court Casual | 20,938 | 66,105 | 2,920,994.27 |
| Femme Footwear Court Casual | 22,797 | 44,752 | 2,520,741.58 |
| Scholar Footwear Boot Collection | 13,903 | 47,928 | 2,400,907.51 |
| Femme Footwear Boot Collection | 7,020 | 17,268 | 1,092,664.43 |
| Femme Footwear Flight Classic | 7,944 | 16,333 | 962,364.25 |

### Bottom 10 categories by provisional positive-stock cost

| Product Category | Positive Stock Records | Positive Quantity | Provisional Stock Cost |
|---|---:|---:|---:|
| Junior Apparel Miscellany | 524 | 1,067 | 21,649.70 |
| Junior Apparel Outer Shells | 363 | 651 | 29,205.40 |
| Junior Apparel Light Shells | 436 | 951 | 32,258.94 |
| Junior Apparel Denim Classics | 1,226 | 2,658 | 46,080.00 |
| Junior Apparel Trousers | 2,539 | 5,465 | 75,435.22 |
| Junior Apparel Crop Pants | 2,863 | 6,733 | 81,535.26 |
| Scholar Footwear Canvas Styles | 1,719 | 3,716 | 95,089.76 |
| Junior Apparel Gift Bundles | 2,879 | 5,882 | 97,940.82 |
| Femme Footwear Modern Legend | 1,199 | 1,653 | 104,965.66 |
| Junior Apparel Printed Tees | 6,742 | 20,579 | 135,624.06 |

### Overall reconciliation

- Product categories: 27.
- Inventory records: 284,755.
- Positive-stock records: 269,506.
- Positive stock quantity: 655,174.
- Provisional positive-stock cost: 31,686,896.88.
- Zero-quantity records: 13,869.
- Negative-quantity records: 1,380.
- Sum of category-level provisional positive-stock costs: 31,686,896.88.

### Interpretation and limitations

Scholar Footwear Flight Classic had the highest provisional positive-stock cost, while Junior Apparel Miscellany had the lowest.

The three highest-cost categories accounted for approximately 38.38% of the provisional positive-stock cost.

These results describe the distribution of recorded positive stock quantities and their associated costs. They do not independently establish demand, profitability, stock ageing or the appropriate quantity to replenish.

Zero-quantity and negative-quantity records remain separately classified and are excluded from this provisional positive-stock valuation.

The valuation is formula-consistent with the dataset's recorded quantity and unit-cost fields, but is not an independently verified physical or accounting valuation.


## 26. Inventory record duration analysis

Inventory record duration was calculated using the Start Date and End Date fields.

For closed records, duration was calculated as the number of calendar days between Start Date and End Date, inclusive.

For open-ended records, the sentinel End Date of 9999-12-31 was replaced with the dataset reporting cutoff of 2026-04-24. These durations therefore represent elapsed observation periods up to the reporting cutoff, not completed inventory periods.

### Record classification

| Record Type | Number of Records |
|---|---:|
| Closed | 262,054 |
| Open-ended | 22,701 |
| Total | 284,755 |

### Duration summary

| Measure | Closed Records | Open-ended Records |
|---|---:|---:|
| Count | 262,054 | 22,701 |
| Mean duration (days) | 28.84 | 79.72 |
| Median duration (days) | 8 | 59 |
| Minimum duration (days) | 1 | 1 |
| Maximum duration (days) | 317 | 328 |

### Closed-record duration percentiles

| Percentile | Duration (Days) |
|---|---:|
| 25th | 3 |
| 50th | 8 |
| 75th | 34 |
| 90th | 87 |
| 95th | 133 |

### Validation

- Total inventory records: 284,755.
- Closed records: 262,054.
- Open-ended records: 22,701.
- Invalid or non-positive calculated durations: 0.
- Latest Start Date: 2026-04-24.
- Latest actual closed End Date: 2026-04-23.
- Reporting cutoff for open-ended records: 2026-04-24.

### Interpretation and limitations

The median closed-record duration was 8 days, compared with an average of 28.84 days. This difference indicates that longer-duration records influence the average.

Open-ended records had a median elapsed duration of 59 days as at the reporting cutoff. These records had not reached a recorded closing date in the dataset.

The analysis measures the validity duration of inventory records. It does not establish the physical age of products, the length of time products remained unsold, or actual shelf-life.


## 27. Inventory record duration by stock status

Inventory record duration was compared across the five recorded Stock Status categories.

Closed records use the inclusive number of calendar days between Start Date and End Date. Open-ended records use elapsed days from Start Date to the reporting cutoff of 2026-04-24.

### Overall duration by stock status

| Stock Status | Records | Mean Duration (Days) | Median Duration (Days) | Minimum | Maximum |
|---|---:|---:|---:|---:|---:|
| Full Price | 261,899 | 33.27 | 9 | 1 | 328 |
| Markdown Tier 1 | 12,091 | 34.54 | 26 | 1 | 219 |
| Markdown Tier 2 | 6,937 | 28.12 | 19 | 1 | 286 |
| Clearance | 3,798 | 10.96 | 3 | 1 | 126 |
| Promo | 30 | 15.73 | 11 | 1 | 53 |

### Duration by stock status and record type

| Stock Status | Record Type | Records | Mean Duration | Median Duration |
|---|---|---:|---:|---:|
| Clearance | Closed | 3,334 | 7.95 | 2 |
| Clearance | Open-ended | 464 | 32.56 | 46 |
| Full Price | Closed | 241,918 | 28.98 | 7 |
| Full Price | Open-ended | 19,981 | 85.13 | 68 |
| Markdown Tier 1 | Closed | 10,665 | 33.49 | 23 |
| Markdown Tier 1 | Open-ended | 1,426 | 42.39 | 46 |
| Markdown Tier 2 | Closed | 6,107 | 26.50 | 17 |
| Markdown Tier 2 | Open-ended | 830 | 40.03 | 46 |
| Promo | Closed | 30 | 15.73 | 11 |

### Validation

- Total records analysed: 284,755.
- Distinct stock statuses: 5.
- Invalid or non-positive durations: 0.
- All records were assigned to a stock status and record type.

### Interpretation and limitations

Markdown Tier 1 had the longest overall median recorded duration at 26 days, followed by Markdown Tier 2 at 19 days. Full Price records had a median duration of 9 days, while Clearance records had a median duration of 3 days.

These are descriptive differences in inventory-record validity periods. They do not establish that longer duration caused markdown classification, that clearance products sold faster, or that products remained physically in stock for the entire recorded period.

Promo results should be interpreted cautiously because the category contains only 30 records.

Open-ended durations represent elapsed observation time up to 2026-04-24 and are not completed inventory periods.

