"""Taza True Cost of Living Index · deterministic offline build, Python 3.9+."""
import argparse
import csv
import io
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from source import BASE, CODES, TABLES, TITLES, WEIGHTS, read, require
from graphics import charts

ROOT = Path(__file__).resolve().parent
C = CODES["cpi"][1:]
W = dict(zip(C, WEIGHTS))
MODES = {"flat_new": "Units - New", "flat_renew": "Units - Renew",
         "villa_new": "Villas - New", "villa_renew": "Villas - Renew",
         "rent_fixed": None, "fixed_cpi": "04"}
FIELDS = {
    "month": "Calendar month in Dubai, YYYY-MM",
    "flat_new": "Headline basket, new flat rent proxy, Jan 2025 = 100",
    "mom_pct": "Headline change from previous month, percent",
    "yoy_pct": "Headline change from same month one year earlier, percent",
    "flat_renew": "Basket with flat renewal proxy, Jan 2025 = 100",
    "villa_new": "Basket with new villa proxy, Jan 2025 = 100",
    "villa_renew": "Basket with villa renewal proxy, Jan 2025 = 100",
    "rent_fixed": "Basket with rent held at Jan 2025, Jan 2025 = 100",
    "fixed_cpi": "Fixed weights using CPI housing in place of rent, Jan 2025 = 100",
    "official_cpi": "DDSE general CPI rebased to Jan 2025 = 100",
    "nonhousing": "Twelve divisions outside housing, Jan 2025 = 100",
    "rent_pp": "New flat rent contribution to headline annual change, percentage points",
    "food_pp": "Food and beverages contribution, annual percentage points",
    "transport_pp": "Transport contribution, annual percentage points",
    "other_pp": "Remaining ten divisions combined, annual percentage points"
}


def rounded(row):
    return {k: round(x, 6) if isinstance(x, float) else x for k, x in row.items()}


def csv_text(rows):
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def as_json(data):
    return json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n"


def pct(x, y):
    return 100 * (x / y - 1)


def name(month):
    return ("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[int(month[-2:])-1]
            + " " + month[:4])


def compute():
    tables = {t: read(t, ROOT/"inputs"/(t+".csv")) for t in TABLES}
    months = sorted(tables["rent"])
    require(months[-1] == max(tables["cpi"]) and months[-1] >= "2026-11",
            "Need both complete tables through at least Nov 2026")
    price = {m: {c: v[0] for c, v in row.items()} for m, row in tables["cpi"].items()}
    for m in months:
        price[m].update({c: v[0] for c, v in tables["rent"][m].items()})

    def relative(m, code):
        return price[m][code] / price[BASE][code] if code else 1

    def pieces(m, mode="flat_new", weights=W):
        return {c: w * relative(m, MODES[mode] if c == "04" else c) for c, w in weights.items()}

    def core(m, exclude=("04",)):
        keep = [c for c in C if c not in exclude]
        return 100 * sum(W[c]*relative(m, c) for c in keep) / sum(W[c] for c in keep)

    def level(m, mode, weights=W):
        return sum(pieces(m, mode, weights).values())

    history, main, comp, sensitivity, tool = [], [], [], [], []
    for i, m in enumerate(sorted(price)):
        row = {"month": m, "nonhousing": core(m), "other_ten": core(m, ("04", "01", "07")),
               "food": 100*relative(m,"01"), "transport": 100*relative(m,"07"),
               "housing": 100*relative(m,"04"), "official_cpi": 100*relative(m,"General Index")}
        for k in list(row)[1:]:
            row[k+"_yoy_pct"] = None if i < 12 else pct(row[k], history[i-12][k])
        history.append(row)
    scenarios = {}
    for r in [0, 20, 30, 40.68, 50, 60]:
        scenarios[f"rent_{r:g}"] = {c: r if c == "04" else W[c]*(100-r)/(100-W["04"]) for c in C}
    alt = {c: tables["cpi"]["2026-01"][c][1] for c in C}
    scenarios["weights_2026"] = {c: 100*v/sum(alt.values()) for c,v in alt.items()}

    for i, m in enumerate(months):
        y = months[i-12] if i >= 12 else None
        x, old = pieces(m), pieces(y) if y else {}
        total, start = sum(x.values()), sum(old.values())
        pp = {c: (x[c]-old[c])*100/start if y else None for c in C}
        row = {"month": m, "flat_new": total,
               "mom_pct": pct(total, level(months[i-1],"flat_new")) if i else None,
               "yoy_pct": pct(total, start) if y else None,
               **{k: level(m,k) for k in MODES if k != "flat_new"},
               "official_cpi": 100*relative(m,"General Index"), "nonhousing": core(m),
               "rent_pp": pp["04"], "food_pp": pp["01"], "transport_pp": pp["07"],
               "other_pp": sum(pp[c] for c in C if c not in ("04","01","07")) if y else None}
        require(list(row) == list(FIELDS), "Data dictionary mismatch")
        if y:
            require(abs(sum(pp.values()) - row["yoy_pct"]) < 1e-8, "Annual contributions mismatch")
        if i == 0:
            require(all(abs(row[k]-100) < 1e-8 for k in MODES), "Wrong index base")
        main.append(rounded(row))
        tool.append(rounded({"month": m, "nonhousing": core(m), "no_school": core(m, ("04","10")),
                             **{k: price[m][c] for k,c in MODES.items() if c and c != "04"}}))
        for c in C:
            comp.append(rounded({"month":m, "slot":c, "component":MODES["flat_new"] if c=="04" else TITLES[c],
                                 "base_weight_pct":W[c], "level":x[c]*100/W[c], "points":x[c],
                                 "share_pct":x[c]*100/total, "yoy_pct":pct(x[c],old[c]) if y else None,
                                 "contribution_pp":pp[c]}))
        for scenario, weights in scenarios.items():
            for mode in ("flat_new","flat_renew"):
                val = level(m,mode,weights)
                sensitivity.append(rounded({"month":m,"scenario":scenario,"lease":mode,
                                            "rent_weight_pct":weights["04"],"level":val,
                                            "yoy_pct":pct(val,level(y,mode,weights)) if y else None}))
    return main, [rounded(r) for r in history], comp, sensitivity, tool


def metadata(main):
    current, prior = main[-1], main[-13]
    m = current["month"]
    date = name(m)
    level, rate = current["flat_new"], current["yoy_pct"]
    renewal = pct(current["flat_renew"],prior["flat_renew"])
    official = pct(current["official_cpi"],prior["official_cpi"])
    contribution = current["food_pp"] + current["transport_pp"]
    hero = ["Dubai living costs", "A renter’s basket · Jan 2025 = 100", f"{level:.2f}", f"{rate:+.2f}%",
            "New flat lease index", "Year on year", "12 CPI divisions + new flat rents",
            f"Taza · DDSE · Jan 2025 to {date}"]
    require(all(len(a) <= b for a,b in zip(hero,[24,41,8,8,22,22,43,58])), "Cover caption too long")
    return {
        "key":"cost", "title":"Taza True Cost of Living Index", "period":"Jan 2025 – "+date,
        "summary":f"In {date}, Taza’s Dubai basket using the new flat rent index stood at {level:.2f} (Jan 2025 = 100), {rate:+.2f}% over a year. Using the flat renewal index instead gave {renewal:+.2f}% over the same year.",
        "context":f"Transport and food together contributed {contribution:+.2f} percentage points to the annual change in the new lease basket. Dubai’s official all-items CPI changed by {official:+.2f}%.",
        "limitations":"Scenario for Dubai renters. Rent replaces the whole housing division, so separate utility bills are excluded. Market indices cannot predict an individual lease or show which rent is cheaper.",
        "method":"Fix the January 2025 Dubai CPI division weights, price the 40.68% housing slot with DDSE’s index of new flat leases, and track the other 12 divisions separately. Rebase each series to January 2025 = 100.",
        "provider":"Dubai Data and Statistics Establishment (DDSE) · Dubai CPI and Residential Rent Price Index",
        "summary_ar":f"بلغ مؤشر تازا لسلة المستأجر في دبي عند استخدام مؤشر إيجارات الشقق بعقود جديدة {level:.2f} نقطة في {m} (يناير 2025 = 100)، وبلغ التغير السنوي {rate:.2f}٪ مقابل {renewal:.2f}٪ عند استخدام مؤشر التجديد.",
        "license":"Dubai Open Data Licence",
        "terms":"The [Dubai Data and Statistics Establishment](https://data.dubai/) publishes the [Consumer Price Index](https://data.dubai/en/l/367110415) and [Residential Rent Price Index](https://data.dubai/en/l/250159075), both with 2024 as base. Taza selected monthly cells, rebased the series and calculated fixed-weight comparisons. The inputs and adapted tables retain the Dubai Open Data Licence available on both source pages. Credit DDSE, link to the original tables and indicate adaptations. No government endorsement is implied.",
        "question":"How much would the same Dubai budget cost under a new lease, a renewal or unchanged rent?",
        "category":"Living costs","hero":hero,"dictionary":FIELDS,
        "keywords":["Dubai cost of living","Dubai inflation","flat rents","DDSE","household budget","Ejari"],
        "latest_period":m,"latest_value":round(level,2),"unit":"index points","base":"January 2025 = 100 · fixed basket with new flat rents",
        "frequency":"monthly","signal":"New flat lease basket",
        "trend":[[r["month"],round(r["flat_new"],2)] for r in main]
    }


def controls(main):
    dates = [r["month"] for r in main]
    money = {"min":0,"max":1000000,"step":1}
    return [["start","From month",dates,dates[0]],["end","To month",dates,dates[-1]],
            ["lease","Rent price series",[["flat_new","Flat · new"],["flat_renew","Flat · renewal"],
            ["villa_new","Villa · new"],["villa_renew","Villa · renewal"],["fixed","Unchanged rent"],["quote","My rental offer"]],"flat_new"],
            ["rent","Starting rent · AED/month",money,4068],
            ["rest","Other costs excluding housing · AED/month",money,5932],
            ["school","Education in other costs?",[["nonhousing","Include"],["no_school","Exclude and reweight"]],"nonhousing"],
            ["quote","My rental offer · AED/month",money,4068],
            ["bills1","Separate housing bills at start · AED/month",money,0],
            ["bills2","Separate housing bills at end · AED/month",money,0]]


def outputs():
    main, history, comp, sensitivity, tool = compute()
    return {"data.csv":csv_text(main),"records.json":as_json(main),"history.csv":csv_text(history),
            "components.csv":csv_text(comp),"sensitivity.csv":csv_text(sensitivity),
            "interactive.json":as_json(tool),"controls.json":as_json(controls(main)),
            "meta.json":as_json(metadata(main)), **charts(main, history)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    check = parser.parse_args().check
    for filename, content in outputs().items():
        target = ROOT/filename
        if check:
            require(target.is_file() and target.read_bytes() == content.encode("utf-8"),
                    "Rebuild mismatch in " + filename)
        else:
            target.write_bytes(content.encode("utf-8"))
    print("Dubai cost index · " + ("verified" if check else "rebuilt"))
