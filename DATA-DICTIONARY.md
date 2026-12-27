# Taza True Cost of Living Index

Fix the January 2025 Dubai CPI division weights, price the 40.68% housing slot with DDSE’s index of new flat leases, and track the other 12 divisions separately. Rebase each series to January 2025 = 100.

### Main table · 23 rows

Field | Type | Definition
---|---|---
| `month` | string | Calendar month in Dubai, YYYY-MM |
| `flat_new` | number | Headline basket, new flat rent proxy, Jan 2025 = 100 |
| `mom_pct` | number | Headline change from previous month, percent |
| `yoy_pct` | number | Headline change from same month one year earlier, percent |
| `flat_renew` | number | Basket with flat renewal proxy, Jan 2025 = 100 |
| `villa_new` | number | Basket with new villa proxy, Jan 2025 = 100 |
| `villa_renew` | number | Basket with villa renewal proxy, Jan 2025 = 100 |
| `rent_fixed` | number | Basket with rent held at Jan 2025, Jan 2025 = 100 |
| `fixed_cpi` | number | Fixed weights using CPI housing in place of rent, Jan 2025 = 100 |
| `official_cpi` | number | DDSE general CPI rebased to Jan 2025 = 100 |
| `nonhousing` | number | Twelve divisions outside housing, Jan 2025 = 100 |
| `rent_pp` | number | New flat rent contribution to headline annual change, percentage points |
| `food_pp` | number | Food and beverages contribution, annual percentage points |
| `transport_pp` | number | Transport contribution, annual percentage points |
| `other_pp` | number | Remaining ten divisions combined, annual percentage points |

A blank CSV field or JSON null denotes missing or inapplicable data. [All tables and columns](tables.json) · [Method and definitions](METHOD.md)
