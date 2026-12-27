"""Taza · DDSE public statistical tables, 2024 = 100. No household records."""
import csv
import io
import math
import re

BASE = "2025-01"
START = {"cpi": "2022-01", "rent": BASE}
TABLES = {"cpi": 367110415, "rent": 250159075}
TITLES = {
    "General Index": "General Index",
    "01": "Food and beverages",
    "02": "Tobacco",
    "03": "Clothing and footwear",
    "04": "Housing, water, electricity, gas and other fuels",
    "05": "Furnishings, household equipment and routine household maintenance",
    "06": "Health",
    "07": "Transport",
    "08": "Information and communication",
    "09": "Recreation, sport and culture",
    "10": "Education",
    "11": "Restaurants and accommodation services",
    "12": "Insurance and financial services",
    "13": "Personal care, social protection and miscellaneous goods and services",
}
RENT = ["RRPI General Index", "Units", "Units - New", "Units - Renew",
        "Villas", "Villas - New", "Villas - Renew"]
CODES = {"cpi": list(TITLES), "rent": RENT}
WEIGHTS = [11.66, 0.32, 4.96, 40.68, 3.51, 0.88, 9.32, 5.69, 2.37, 8.15, 6.10, 1.26, 5.10]
HEADINGS = ["month", "series", "value", "weight"]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def serial(month):
    require(re.fullmatch(r"20[0-9]{2}-(0[1-9]|1[0-2])", month), "Invalid month")
    return int(month[:4]) * 12 + int(month[5:])


def check(table, rows):
    codes = CODES[table]
    months = sorted(rows)
    require(months and months[0] == START[table], f"{table} start date changed")
    last = None
    for pos, month in enumerate(months):
        require(serial(month) == serial(START[table]) + pos, f"Gap before {month} in {table}")
        row = rows[month]
        require(set(row) == set(codes), f"Incomplete {table} categories for {month}")
        for code in codes:
            value, weight = row[code]
            require(math.isfinite(value) and 25 <= value <= 500 and 0 < weight <= 100,
                    f"Invalid {table} level or weight for {month}")
            if last:
                require(.70 <= value / last[code][0] <= 1.30, f"Large jump in {code} for {month}")
        require(row[codes[0]][1] == 100, f"Invalid general weight for {month}")
        if table == "cpi":
            w = [row[c][1] for c in codes[1:]]
            require(abs(sum(w) - 100) < .1, f"CPI weights for {month}")
            if month == BASE:
                require(w == WEIGHTS, "Reference weights changed")
        else:
            require(abs(row["Units"][1] + row["Villas"][1] - 100) < .1,
                    f"RRPI weights for {month}")
            for name in ("Units", "Villas"):
                require(abs(row[name][1] - row[name+" - New"][1] - row[name+" - Renew"][1]) < .1,
                        f"RRPI split for {month}")
        last = row
    return rows


def read(table, path):
    result = {}
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream)
        require(next(reader) == HEADINGS, f"Invalid {table} columns")
        for month, code, value, weight in reader:
            row = result.setdefault(month, {})
            require(code not in row, f"Duplicate in {table} for {month}")
            row[code] = float(value), float(weight)
    return check(table, result)


def encode(table, rows):
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(HEADINGS)
    for m in sorted(rows):
        for code in CODES[table]:
            writer.writerow([m, code, *rows[m][code]])
    return out.getvalue()
