# NZ retail banking | Arrears watch

**Sreenath Suman · Independent study.** The loan book, locations and changes are synthetic. No bank records or sector benchmarks are used.

## Power BI dashboard

[![Power BI: monthly arrears trends, overdue balances by loan type and regional exposure](screenshots/Credit_Risk.png)](screenshots/Credit_Risk.png?raw=true)

## Data quality checks

All 28,800 loan and month records were unique. January has no previous month, so both prior fields are empty for 2,400 loans. The remaining 26,400 records matched their preceding month.

## Start here

Extract the folder and open **Dashboard.html** in your browser. Select December and compare mortgages with personal loans. The [SQL](monitor.sql) and [Power BI source](PowerBI/) show how the measures are defined.

[Download the complete project (ZIP)](https://github.com/Sree0-0-9/nz-retail-banking-credit-risk/archive/refs/heads/main.zip)

[Open the standalone Power BI report](PowerBI/Credit_Risk.pbix). The PBIX contains the refreshed synthetic snapshot and the revised Desktop layout.

## Decision for the collections lead

[Open the interactive dashboard](Dashboard.html) after extracting this folder. Select December 2026 and compare exposure with incidence. Of 2,400 loans, mortgages carry NZ$9,619,862 at least 30 days overdue on NZ$444,621,533 drawn (2.16%). Personal loans have only NZ$931,070 overdue but a 10.61% balance share. Investigate the mortgage balances by size and the personal loan queue by new entry. One statistic cannot prioritise both.

Switch to Auckland and Personal, then compare July with December. The generator deliberately increases late payment arrivals from August. It does not identify a real geographic risk or a cause. Ask for origination mix and payment histories before drawing conclusions.

## Reproduce

Run `python build.py` (standard library, Python 3.10+). [SQL](monitor.sql) checks days past due (DPD), uses the previous consecutive month to classify accounts and aggregates to one row per month, product and region. The fixed panel has 2,400 loans x 12 months. No openings, closures, defaults or write offs are modelled. This is arrears monitoring, not a loss forecast.

* [Account audit](movements.csv): one loan at each snapshot, NZD whole dollars. Month start is the reporting key. A 30+ balance means **the entire outstanding balance** of a qualifying loan, not the missed payment. 90+ is a subset.
* [Reporting table](risk.csv): divide total late by total drawn for the same month and filter. Never sum monthly stocks. An exit is below 30, not necessarily current. January has no transition baseline.
* Check: prior overdue accounts + entered less exited = current overdue accounts, for every product and region. December has 50 entries and 43 exits. Portfolio rates are balance weighted.

See [Power BI](PowerBI/README.md) for the editable model and report. The offline dashboard needs no installation.
