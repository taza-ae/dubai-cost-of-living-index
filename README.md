<p align="center"><a href="https://taza.ae/research/studies/dubai-cost-of-living-index/?utm_source=github&utm_medium=referral&utm_campaign=dubai-cost-of-living-index&utm_content=cover"><img src="cover.jpg" alt="In Nov 2026, Taza’s Dubai basket using the new flat rent index stood at 107.89 (Jan 2025 = 100), +4.23% over a year. Using the flat renewal index instead gave +5.51% over the same year." width="100%"></a></p>

# Taza True Cost of Living Index

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25676966.svg)](https://doi.org/10.5281/zenodo.25676966) &nbsp; **Jan 2025 – Nov 2026** · [Dubai indices](https://taza-ae-dubai-indices.static.hf.space/) · [Read the study on Taza](https://taza.ae/research/studies/dubai-cost-of-living-index/) · [Research library](https://taza.ae/research/studies/)

**[Open the calculator](https://taza.ae/research/desk/dubai-cost-of-living-index/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-cost-of-living-index) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

### Latest reading · 2026-11

**107.89 index points** · New flat lease basket

In Nov 2026, Taza’s Dubai basket using the new flat rent index stood at 107.89 (Jan 2025 = 100), +4.23% over a year. Using the flat renewal index instead gave +5.51% over the same year.

January 2025 = 100 · fixed basket with new flat rents. [Latest reading and history in JSON](latest.json) · [Full index panel](https://taza-ae-dubai-indices.static.hf.space/)

> Scenario for Dubai renters. Rent replaces the whole housing division, so separate utility bills are excluded. Market indices cannot predict an individual lease or show which rent is cheaper.

## Launch analysis · December 2026

## The bill grew at almost the same rate. What drove it changed.

In January 2026, rent accounted for **85% of the annual increase** in a Dubai budget priced at new flat rents. By November, rent accounted for **17%**. The annual increase in the whole budget was almost identical on those two dates, at 4.28% and 4.23%.

For a renter who had already negotiated the next year's lease, the distinction mattered. Food and transport together added just 0.31 percentage points to the January rate. In November they added **2.90 points**, more than four times the contribution from rent. Imagine a basket that cost AED 10,000 a month in November 2025. A year later it would cost about AED 423 more per month, of which AED 290 came from those two categories.

That AED 10,000 is a scale for reading the results. We have no evidence that it is what a typical household spends. The [Taza](https://taza.ae/) index answers a narrower question. How much would it cost to buy the same mix of goods and services if the housing part of the budget moved with a particular type of Dubai lease?

![Annual contributions to the new flat basket. Food and transport overtook new flat rents in September 2026.](chart.svg)

### How to read the November figure

The new flat basket reached **107.89 in November 2026**, with January 2025 set to 100. That is a 7.89% rise across 22 monthly intervals. Over the final twelve months it rose 4.23%. From October to November it fell 0.28%. Each figure compares the same endpoint with a different starting point.

We use two public tables from the Dubai Data and Statistics Establishment (DDSE). Its [Consumer Price Index](https://data.dubai/en/l/367110415) gives a price series for each of 13 divisions of spending and a weight for each one. Its [Residential Rent Price Index](https://data.dubai/en/l/250159075) separates flats from villas and new contracts from renewals. Both tables extend through November 2026 in the first edition.

The January 2025 CPI table puts 40.68% of spending in housing, water, electricity, gas and other fuels. We give that entire share to the new flat rent index and keep the other 12 divisions at their January weights. That choice gives lease prices considerable influence. It also leaves **separate utility bills outside the index**. The calculator has space for actual charges at both dates. The article tests how the result changes if rent gets a smaller share.

Dubai's official CPI measures a wider range of housing costs and its published weights change over time. A fixed mix lets us isolate what happens when we change just the lease series. It does not represent a particular income group or describe every household.

### How did two smaller bills outweigh rent?

At November 2025 prices, transport took about nine dirhams of every hundred in this basket. Rent took 42. A year later, the transport division had risen 20.16%, against 1.69% for new flat rents. The smaller item added more than twice as much to the total.

| Part of the new flat basket | Share in November 2025 | Price change to November 2026 | Contribution to annual growth | Extra monthly AED per 10,000 |
|---|---:|---:|---:|---:|
| Transport | 9.19% | +20.16% | +1.85 points | 185 |
| Food and beverages | 11.40% | +9.20% | +1.05 points | 105 |
| New flat rents | 42.19% | +1.69% | +0.71 points | 71 |
| Ten remaining divisions | 37.23% | +1.66% | +0.62 points | 62 |
| **Whole basket** | **100%** | **+4.23%** | **+4.23 points** | **423** |

[Reproduce the AED 423 comparison](https://taza-ae-dubai-indices.static.hf.space/dubai-cost-of-living-index/explore.html#start=2025-11&end=2026-11&lease=flat_new&rent=4219&rest=5781&school=nonhousing&quote=4219&bills1=0&bills2=0) using AED 4,219 of rent, AED 5,781 of other expenses and no separate bills. The default calculator starts in January 2025 and uses that month’s weights.

The shares are the cost of each part divided by the cost of the whole at the start of the comparison. The underlying basket stays fixed. Its spending shares move as prices change. This is how a January 2025 rent weight of 40.68% became a 42.19% share by November that year. The table rounds each entry separately.

![Contributions to the annual change in the November 2026 basket, in percentage points.](drivers.svg)

The full [component table](components.csv) tells a more detailed story. All 13 components rose over the year. Clothing and footwear added 0.22 points. Restaurants and accommodation added another 0.12. Education took about eight dirhams of every hundred at the start of the year but added only 0.05 points. A household facing a particular school's fee increase could see something quite different.

The transport figure also illustrates why the date on a comparison matters. The DDSE transport index fell from 118.36 in October 2026 to 116.88 in November. Yet its annual growth accelerated from 19.34% to 20.16%. A year earlier, it had fallen more sharply, from 99.18 to 97.27. The lower starting point lifted the annual rate even as the latest monthly bill eased. The transport category covers more than petrol. Adding the cost of a tank of fuel on top would count some transport spending twice.

### When did the pressure move away from housing?

For the first eight annual readings of 2026, the contribution from new flat rents exceeded that from food and transport combined. The gap narrowed to 0.11 points in August. In September food and transport moved ahead, adding 2.28 points against 1.66 from rent. By November their share of the annual rise had reached 68.5%.

There is a second way to test that finding. Set the rent data aside and go back to the broader CPI table. Keep the same 12 non-housing divisions and compare them with the official housing division, which includes utilities. This extends the monthly history back to January 2022, three years before the first observations in the rent table.

![Annual price growth in the twelve non-housing divisions and the official CPI housing division from January 2023.](history.svg)

In November 2024, the non-housing basket was just 0.10% above a year earlier, while the housing division rose 7.20%. In November 2025 the corresponding figures were 0.84% and 5.29%. In November 2026, **prices outside housing rose 6.09%, ahead of housing at 5.33%**. That was the first such reading since January 2023 in this [comparison](history.csv).

This test gives the two crossovers different dates for a reason. September compares contributions to a renter's total, which depend on both price movements and spending shares. November compares the growth rates of two separate groups, and one of those groups includes a wider set of housing costs. The comparison uses today's available historical data and a fixed set of January 2025 weights throughout.

### Did a tenant renewing a lease face a different year?

Holding the rest of the basket constant, the annual increase was 5.51% for a flat renewal and 4.23% for a new flat contract. The gap between the two villa baskets was wider still. New villa rents were almost unchanged over the year, while the renewal series rose 6.46%.

| Lease price series used | Change in rent index, Nov 2025 to Nov 2026 | Change in whole basket | Basket level in Nov 2026, Jan 2025 = 100 |
|---|---:|---:|---:|
| Flat, new | +1.69% | +4.23% | 107.89 |
| Flat, renewal | +4.71% | +5.51% | 108.33 |
| Villa, new | +0.02% | +3.55% | 106.50 |
| Villa, renewal | +6.46% | +6.24% | 109.22 |

![New flat and renewal baskets, each starting at 100 in January 2025. The renewal basket moved ahead in October 2026.](leases.svg)

The annual growth rate for the flat renewal basket first edged ahead of the new lease basket in July 2026, by only 0.01 percentage points. It took until October for the cumulative increase since January 2025 to pull ahead. Both comparisons are sensitive to small revisions near the crossing.

This tells us little about whether a particular tenant should move. A lower starting rent can rise faster and still finish below a higher one. The indices track separate groups of contracts. They do not follow a tenant from one flat to another or give a price for a particular home. The calculator therefore starts every scenario at the same rent and lets you substitute an actual offer.

### What if rent takes half the budget?

Reassigning money to rent can reduce measured inflation in a year when rent rises more slowly than the rest of the basket. In the [sensitivity test](sensitivity.csv), changing the initial rent share from 30% to 50% takes annual growth in the new flat basket from 4.71% to 3.82%. That says nothing about how easy the higher rent is to afford.

| Rent share in January 2025 | New flat basket, annual change to Nov 2026 | Flat renewal basket |
|---|---:|---:|
| 20% | +5.16% | +5.80% |
| 30% | +4.71% | +5.66% |
| 40.68% | +4.23% | +5.51% |
| 50% | +3.82% | +5.38% |
| 60% | +3.39% | +5.25% |

We also repeated the entire calculation with the weights published for January 2026. The transport weight had risen from 9.32% to 11.67%, while the food weight had fallen from 11.66% to 9.59%. Applying that later mix to both dates gave **4.53%** annual growth for the new flat basket. The ranking of the two flat scenarios survived the change.

A separate check restores the entire CPI housing division, keeping all the January 2025 weights. Annual growth becomes 5.77%, compared with 5.47% in the published general CPI. The 1.54-point difference between 5.77% and our 4.23% isolates the effect of changing the housing series in this calculation. The remaining difference with the published CPI can reflect weights, aggregation and rounding. We cannot allocate it precisely from the public division totals.

### How to use your own numbers

Divide annual rent by twelve and enter that monthly equivalent. Add the amount you spend outside housing in the starting month. Enter any separately billed utilities or housing fees in the two bill fields, leaving rent out of both. If you exclude education, the calculator redistributes the other spending across the remaining eleven divisions. Set the total you enter to match what you actually want to cover.

For a lease that stays unchanged, select **Unchanged rent**. For a specific proposal, select **My rental offer** and enter its monthly equivalent. Compare the difference with the market scenarios in the table. A household with no rent change still needs about AED 61 more for each AED 1,000 of the standard non-housing basket between November 2025 and November 2026. Excluding education raises that figure to about AED 70 per AED 1,000 because more of the budget then goes to categories that rose faster.

The figures are monthly equivalents. The number of rent cheques, cash needed for deposits, moving costs and changes in consumption can all alter what leaves the bank account in any one month. See the [monthly series](data.csv), [source tables and calculation](METHOD.md) and [independent worked example](notebook.py).

## بالعربية

ارتفعت تكلفة سلة المستأجر في دبي عند استخدام مؤشر إيجارات الشقق بعقود جديدة بنسبة **4.23٪** بين نوفمبر 2025 ونوفمبر 2026، مقابل **5.51٪** عند استخدام مؤشر تجديد عقود الشقق. وبلغ مؤشر السلة الأولى 107.89 نقطة في نوفمبر 2026، على أساس أن يناير 2025 يساوي 100 نقطة.

في يناير 2026 شكّل الإيجار نحو 85٪ من الزيادة السنوية في تكلفة السلة الأولى، وانخفضت حصته من الزيادة إلى نحو 17٪ في نوفمبر. وفي ذلك الشهر ساهم النقل والأغذية والمشروبات معاً بنحو 68.5٪ من الزيادة السنوية. فإذا بلغت تكلفة السلة 10 آلاف درهم شهرياً في نوفمبر 2025، ارتفعت بعد عام بنحو 423 درهماً، منها 290 درهماً للنقل والأغذية والمشروبات. هذا المبلغ مثال حسابي ولا يمثل متوسط إنفاق الأسر.

استخدمت تازا بيانات مؤسسة دبي للبيانات والإحصاء وثبّتت أوزان يناير 2025، واستبدلت مجموعة السكن والمياه والكهرباء والغاز والوقود بالكامل بمؤشر الإيجار. يمكن إدخال فواتير الخدمات المنفصلة في الحاسبة لكل من الشهرين. ويقيس المؤشر تغير الأسعار، ولا يحدد قيمة إيجار شقة بعينها أو مقدار الزيادة المسموح بها عند التجديد.

## What is in this release

How much would the same Dubai budget cost under a new lease, a renewal or unchanged rent? [Open the tool](https://taza-ae-dubai-indices.static.hf.space/dubai-cost-of-living-index/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-indices.static.hf.space/dubai-cost-of-living-index/dubai-cost-of-living-index.zip) includes an offline copy in `explore.html`.

**Main table · 23 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [components.csv](components.csv) · 299 rows
- [history.csv](history.csv) · 59 rows
- [sensitivity.csv](sensitivity.csv) · 322 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Updates and release policy

Taza checks for new observations each month. `latest_period` is the latest observation accepted for this series. A new check alone does not change that date. The feature above preserves the context of the first edition. For the current reading use [latest.json](latest.json) or the [live feed](https://taza-ae-dubai-indices.static.hf.space/dubai-cost-of-living-index/latest.json). The series may lag the calendar when a source is delayed.

Run `python3 refresh.py` in a **separate working copy** for a source check and local rebuild. This command can update the working data files. The downloaded release remains a fixed, citable edition. Compare the result against the previous tables and review revisions before using a new observation.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Chart](chart.svg) · [Drivers](drivers.svg) · [History](history.svg) · [Leases](leases.svg) · [Trend](trend.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="Taza True Cost of Living Index" src="https://taza.ae/research/desk/dubai-cost-of-living-index/embed.html" width="100%" height="720" loading="lazy" referrerpolicy="no-referrer" style="border:0"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-cost-of-living-index/">Taza Research (taza.ae)</a> · Taza True Cost of Living Index<br>Data from Dubai Data and Statistics Establishment (DDSE) · Dubai CPI and Residential Rent Price Index.</p>
```

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-cost-of-living-index/), “Taza True Cost of Living Index” v1.0.0. Data from Dubai Data and Statistics Establishment (DDSE) · Dubai CPI and Residential Rent Price Index. https://doi.org/10.5281/zenodo.25676966

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [Taza Rental Pressure Index](https://github.com/taza-ae/dubai-rental-pressure-index)
- [Taza Dubai Affordability Index](https://github.com/taza-ae/dubai-affordability-index)
- [Dubai monthly rent payments. What does zero interest cost?](https://github.com/taza-ae/dubai-monthly-rent-payments)
- [The UAE petrol bill that depends on when you drive](https://github.com/taza-ae/uae-fuel-tank-cost)
- [How much of Dubai’s peak toll did free trips offset?](https://github.com/taza-ae/dubai-salik-peak-and-free)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
