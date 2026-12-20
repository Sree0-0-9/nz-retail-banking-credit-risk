# Arrears watch | Power BI source

Independent simulation by Sreenath Suman. Extract the entire project before opening Book.pbip in Power BI Desktop with project and enhanced report support. Keep both sibling folders. Select Refresh to load the synthetic snapshot; no service account or external file path is required. No PBIX or published report is included.

Balances use the latest visible month. December total drawn: NZ$471,184,975; the 30+ share rounds to 2.36%. January has no transition baseline.

The imported Book table embeds a compressed copy of ../risk.csv. For repeat refreshes, create a text parameter named SourcePath pointing to that CSV and replace the query in Advanced Editor with Refresh-from-CSV.pq. Measures.dax is a DAX query for inspecting totals, not a single measure. The four visuals share one table and can cross-filter. Dates used as chart labels are ISO text for chronological sorting.

Check the report against the accompanying calculations before publication. The project files were generated from source; Desktop rendering and DAX execution have not been tested here.
