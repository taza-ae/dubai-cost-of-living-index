# Taza True Cost of Living Index

Taza measures the change in the price of a fixed **division-level** renter budget. The headline series is `flat_new`. The index is dimensionless. January 2025 equals 100. A monthly cost in AED requires a starting budget supplied by the reader.

## Sources and vintages

The Dubai Data and Statistics Establishment (DDSE) publishes both tables on the Dubai Data portal. The first edition used the public tables as retrieved on 27 December 2026. November 2026 was the last complete observation in both. The bundled files contain selected numeric cells and identifiers, with the original English series names for rents and codes for CPI. They contain no leases, addresses or household records.

| Table | Public source | Monthly coverage used in the first edition | Fields retained |
|---|---|---|---|
| 367110415 | [Consumer Price Index, base 2024](https://data.dubai/en/l/367110415) · [public JSON](https://data.dubai/o/dda/data-services/dataset-metadata?datasetId=367110415) | January 2022 to November 2026, 59 months × 14 rows | Year, Month_Number, Code, Value, Weight |
| 250159075 | [Residential Rent Price Index, base 2024](https://data.dubai/en/l/250159075) · [public JSON](https://data.dubai/o/dda/data-services/dataset-metadata?datasetId=250159075) | January 2025 to November 2026, 23 months × 7 rows | Year, Month_Number, Type, Value, Weight |

DDSE reports the general CPI and 13 divisions in [inputs/cpi.csv](inputs/cpi.csv). The longer back series has missing values in some divisions before 2022. We start the comparison of complete annual calendar years in January 2022. The Ejari-based [inputs/rent.csv](inputs/rent.csv) starts in January 2025. We use the four contract segments and retain the three broader indices for validation. Rent weights supplied with that table are used solely to check consistency.

Each input has four fields. `month` combines Year and Month_Number as YYYY-MM. `series` is the original CPI Code, including leading zeros, or the RRPI Type. `value` is the index level as published, 2024 = 100. `weight` is the division or segment weight as a percentage of its own general index. The published general series have weight 100. The rent table contains nested groups. Never add the parent and child weights to form a basket.

## Fixed basket

Use the 13 weights published for January 2025, the first month of overlap. Treat them as nominal budget shares in that month, a modelling convention. Prices within each division move according to the publisher's series. We hold the across-division mix fixed and cannot freeze or inspect the individual items, quality adjustments or subweights underlying a DDSE series.

| CPI code | Division or replacement | Weight (%) |
|---|---|---:|
| 01 | Food and beverages | 11.66 |
| 02 | Tobacco | 0.32 |
| 03 | Clothing and footwear | 4.96 |
| 04 | New flat rents, DDSE `Units - New` | 40.68 |
| 05 | Furnishings, household equipment and routine household maintenance | 3.51 |
| 06 | Health | 0.88 |
| 07 | Transport | 9.32 |
| 08 | Information and communication | 5.69 |
| 09 | Recreation, sport and culture | 2.37 |
| 10 | Education | 8.15 |
| 11 | Restaurants and accommodation services | 6.10 |
| 12 | Insurance and financial services | 1.26 |
| 13 | Personal care, social protection and miscellaneous goods and services | 5.10 |

The 40.68 weight belongs to **all housing, water, electricity, gas and other fuels** in the original CPI. We assign the full weight to a single rent proxy. It is neither an estimate of a typical renter's rent share nor an attempt to extract the pure rent component of CPI. Keeping CPI 04 and adding a rent series would overlap. Separate utility, cooling and housing fee changes are outside the published renter basket. Transport already covers a range of spending, so the calculation adds no separate petrol or commuting charge. Costs can be omitted when the full housing division is replaced, and rent changes can have too much influence. The sensitivity table quantifies the effect of changing that weight.

### Equations

Let b be January 2025. For component i, let w(i) denote its weight in percentage units and p(i,t) its source index in month t. The weights sum to 100. The base-month price is always the corresponding segment's own price.

```text
component points(i,t)    = w(i) × p(i,t) / p(i,b)
basket I(t)              = sum of all 13 component points at t
change from s to t (%)   = 100 × (I(t) / I(s) − 1)
current share(i,s) (%)   = 100 × points(i,s) / I(s)
contribution(i,s,t) (pp) = 100 × (points(i,t) − points(i,s)) / I(s)
```

Contributions sum to the basket's percentage change. For annual growth, s is the same calendar month a year before t. Multiplying a division's annual growth rate by its January 2025 share gives a different result if its effective share moved by s. For example, transport in November 2025 contributes 9.32 × 97.27 / 95.35 points to an index of 103.50657. By November 2026 its price series reaches 116.88. Its contribution to the annual change is 100 × 9.32 × (116.88 − 97.27) / 95.35 / 103.50657, or 1.85 percentage points.

To scale the index to a starting cost B in AED, multiply B by I(t) / I(s). This preserves the component shares implicit in I(s). A share of the total increase divides a component's contribution by the unrounded overall percentage change. Interpret that share only when the denominator is materially positive. The article's AED 10,000 example scales the November 2025 basket. The calculator initially scales the January 2025 basket.

### Comparisons and calculator

* Change only the proxy at code 04 to `Units - Renew`, `Villas - New` or `Villas - Renew`. These are separate DDSE series with their own base levels. The labels “flat” and “renewal” stand for the source's “Units” and “Renew”. A level comparison of rebased baskets shows cumulative growth, never a difference in AED between contract groups.
* `rent_fixed` holds the rent relative at 1 from January 2025. `fixed_cpi` instead restores the original CPI 04 price series at the fixed weight. `official_cpi` simply rebases the published General Index. We do not attempt to reproduce DDSE's aggregation process.
* For a subset, divide the sum of its component points by the sum of its original weights and multiply by 100. We apply this to the twelve non-housing divisions and to ten divisions omitting codes 01, 04 and 07. Earlier CPI history uses the same fixed weights retrospectively. There is no backcast for leases.
* For rent sensitivity, set w(04) to r, then multiply every other w(i) by (100 − r) / 59.32. The alternative `weights_2026` uses the January 2026 CPI weights throughout, rescaled to sum to 100 because the rounded source weights sum to 99.99. All tests still price from January 2025.
* The calculator takes the starting monthly rent R and spending outside housing N as user-defined values. Its end cost equals R times the chosen rent index ratio plus N times the non-housing ratio plus separate end bills. For unchanged rent, use a ratio of 1. For an actual offer, substitute the entered monthly amount for the whole rent term. The starting total includes starting bills. Both bill inputs default to zero. No percentage change is defined for a zero starting total.
* To exclude education, renormalise the subset excluding codes 04 and 10. The amount N is then the budget for those eleven divisions. Changing the selected dates while keeping the same starting amounts resets the starting shares. To reproduce any published annual figure exactly, scale the full index or use the effective starting shares from the component table. Whole AED inputs may round the result slightly.

## Data dictionary

[Monthly data](data.csv) and [JSON records](records.json) contain the same observations, one row per common month.

| Field | Meaning |
|---|---|
| month | Dubai calendar month, YYYY-MM |
| flat_new | Headline basket with new flat rents |
| mom_pct, yoy_pct | Headline change in percent from the previous month and from twelve months earlier |
| flat_renew | Basket with flat renewals |
| villa_new, villa_renew | Baskets with new villa contracts and villa renewals |
| rent_fixed | Basket with rent unchanged since January 2025 |
| fixed_cpi | Fixed January 2025 weights and the original CPI housing division |
| official_cpi | DDSE general CPI rebased |
| nonhousing | Twelve-division basket excluding code 04 |
| rent_pp, food_pp, transport_pp, other_pp | Annual percentage point contributions of the rent proxy, codes 01 and 07, and the other ten divisions to flat_new |

All basket and rebased series use January 2025 = 100. Missing changes are blank in CSV and null in JSON. There is no interpolation, seasonal adjustment or annualisation of partial years. Six decimal places in calculated files support reconciliation. They do not imply that source prices are measured that precisely.

* [components.csv](components.csv) has the month and original two-digit `slot`, the selected `component`, January `base_weight_pct`, rebased `level`, component `points`, current `share_pct`, component `yoy_pct` and annual `contribution_pp` to the new flat basket.
* [history.csv](history.csv) has rebased `nonhousing`, `other_ten`, `food`, `transport`, original CPI `housing` and `official_cpi`, plus the corresponding annual changes ending in `_yoy_pct`. Levels start in January 2022 and annual comparisons in January 2023.
* [sensitivity.csv](sensitivity.csv) reports each `scenario`, `lease`, January `rent_weight_pct`, rebased `level` and `yoy_pct` by month.
* [interactive.json](interactive.json) has the two rebased non-housing series, with and without education (`nonhousing` and `no_school`), plus original DDSE **rent-only** levels for the four contract segments. The same segment names in the main table refer to complete baskets.

## Reproduction and updates

Use Python 3.9 or later with its standard library from the repository root.

```sh
python3 build.py --check
python3 build.py
python3 notebook.py
```

The first command reconstructs the generated tables, explorer inputs, metadata and four SVG charts in memory and compares their bytes with the saved files. The second rewrites them offline. The example independently verifies the headline from the public inputs. The article and its figures in prose describe the first edition. Charts follow the latest available period. The contribution and lease charts show up to 36 months and the historical comparison up to 60 annual readings.

To check for a new release, run the following in a working copy with network access.

```sh
python3 refresh.py
python3 build.py --check
```

The updater fetches the two public JSON tables linked above. A calendar month must have ended in Dubai, both providers' tables must reach the same month, and each included month must contain every expected row exactly once. The current partial calendar month is skipped. A missing publication in both tables leaves the latest period unchanged. A mismatch between the publication dates, a missing past month, changed codes or weights in the base, a historical revision or a level moving more than 30% in one month stops the refresh for review. A new base year or changed endpoint requires review of the series and the source mapping. The updater does not silently roll an older price forward.

A staged build and offline check run before any generated files are replaced. A successful run reports how many complete months were added. An unchanged source returns zero new months. Delivery depends on the source's publication schedule. The code does not schedule itself.

## Interpretation and credit

Price evolution is only one part of living costs. Changes in household size, area, property quality, usage, a negotiated renewal or a school switch can dominate a real budget. The published aggregates cannot identify those effects or support neighbourhood cost rankings, individual legal rent limits, a representative minimum income or the amount needed to preserve a particular standard of living.

Credit DDSE and link to both source tables. The original and adapted data retain the Dubai Open Data Licence linked from the public dataset pages. Taza selected fields, changed the layout, rebased series and calculated experimental baskets. These calculations are independent of DDSE. No government endorsement is implied.
