# Rebuild the renter basket independently from two small public input tables.
import csv
from pathlib import Path

def rows(path):
    with Path(path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

cpi = rows("inputs/cpi.csv")
rent = rows("inputs/rent.csv")
base = "2025-01"
weights = {r["series"]: float(r["weight"]) for r in cpi
           if r["month"] == base and r["series"].isdigit()}
weights["Units - New"] = weights.pop("04")
assert len(weights) == 13 and abs(sum(weights.values()) - 100) < 1e-8
levels = {(r["month"], r["series"]): float(r["value"]) for r in cpi + rent}

def cost(month, item):
    return weights[item] * levels[month, item] / levels[base, item]

def basket(month):
    return sum(cost(month, item) for item in weights)

main = rows("data.csv")
for row in main:
    assert abs(basket(row["month"]) - float(row["flat_new"])) < 1e-6
print("Reconstructed", len(main), "monthly index levels.")

for year, month in [(2026, 1), (2026, 11)]:
    end, start = f"{year}-{month:02}", f"{year-1}-{month:02}"
    pp = {item: 100 * (cost(end, item) - cost(start, item)) / basket(start)
          for item in weights}
    rate = 100 * (basket(end) / basket(start) - 1)
    food_transport = pp["01"] + pp["07"]
    assert abs(sum(pp.values()) - rate) < 1e-8
    print(end, f"annual change {rate:.2f}%, rent {pp['Units - New']:.2f} pp,"
          f" food and transport {food_transport:.2f} pp")
    if month == 11:
        share = 100 * food_transport / rate
        assert round(rate, 2) == 4.23 and round(share, 1) == 68.5
        print(f"Food and transport accounted for {share:.1f}% of the extra cost.")
