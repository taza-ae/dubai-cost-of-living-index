"""Download two open DDSE tables. Publish local changes only after validation."""
import datetime as dt
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request

sys.dont_write_bytecode = True
from source import TABLES, START, TITLES, check, encode, read, require, serial

ROOT = Path(__file__).resolve().parent
URL = "https://data.dubai/o/dda/data-services/dataset-metadata?datasetId="


def download(table):
    req = urllib.request.Request(URL + str(TABLES[table]), headers={
        "Accept": "application/json", "User-Agent": "Taza-Index/1.0 (+https://taza.ae/)"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=35) as response:
                result = json.load(response)
            require(result["success"] is True and isinstance(result["data"], list),
                    f"No public data for {table}")
            return result["data"]
        except (OSError, json.JSONDecodeError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def extract(table, items, open_month):
    result = {}
    for item in items:
        year, month = item["Year"], item["Month_Number"]
        require(type(year) is int and type(month) is int, "Invalid calendar fields")
        m = f"{year:04}-{month:02}"
        serial(m)
        require(m <= open_month, "Future observation")
        if m < START[table] or m == open_month:
            continue
        if table == "cpi":
            code = item["Code"]
            require(TITLES[code] == item["Title"], "CPI category changed")
        else:
            code = item["Type"]
        monthdata = result.setdefault(m, {})
        require(code not in monthdata, f"Duplicate {table} cell for {m}")
        monthdata[code] = float(item["Value"]), float(item["Weight"])
    return check(table, result)


def update():
    current = dt.datetime.now(dt.timezone(dt.timedelta(hours=4))).strftime("%Y-%m")
    fresh = {name: extract(name, download(name), current) for name in TABLES}
    latest = max(fresh["cpi"])
    require(latest == max(fresh["rent"]), "CPI and rents have different last complete months")
    previous = {}
    for name in TABLES:
        old = previous[name] = read(name, ROOT/"inputs"/(name+".csv"))
        require(max(old) <= latest, f"{name} ends earlier than saved inputs")
        for month in old:
            require(old[month] == fresh[name].get(month),
                    f"{name} revision at {month} needs review")
    prior = max(previous["rent"])
    with tempfile.TemporaryDirectory(dir=ROOT) as folder:
        stage = Path(folder)
        (stage/"inputs").mkdir()
        for path in ROOT.glob("*.py"):
            shutil.copyfile(path, stage/path.name)
        for name in TABLES:
            (stage/"inputs"/(name+".csv")).write_text(encode(name, fresh[name]), encoding="utf-8")
        for flags in ([], ["--check"]):
            subprocess.run([sys.executable, "-B", "build.py", *flags],
                           check=True, cwd=stage, stdout=subprocess.PIPE)
        for source in sorted(stage.rglob("*")):
            if source.is_file() and source.suffix in {".json", ".csv", ".svg"}:
                target = ROOT/source.relative_to(stage)
                if not target.exists() or target.read_bytes() != source.read_bytes():
                    os.replace(source, target)
    print(f"Dubai cost index · {latest} · {serial(latest) - serial(prior)} new complete month(s)")


if __name__ == "__main__":
    try:
        update()
    except Exception as error:
        sys.exit("Dubai cost index refresh stopped · " + str(error).splitlines()[0])
