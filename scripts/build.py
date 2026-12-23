"""Build births in Malaysia by ethnic group and sex (yearly since 2000) and births on every day since 1920.

Sources: birth_sex_ethnic.csv (Department of Statistics Malaysia) and births.csv (National Registration Department),
both listed on data.gov.my. Writes data/births-by-ethnic-group.csv, data/births-daily.csv and
data/same-number-dates.csv. Standard library only. Run: python3 scripts/build.py

The daily file stopped at 31 July 2023. If it moves or disappears, the job keeps the copy already in data/;
if it resumes, the new days are added like any others.
"""
import csv
import io
import statistics
import urllib.error
import urllib.request
from datetime import date, timedelta
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
YEARLY = "https://storage.dosm.gov.my/demography/birth_sex_ethnic.csv"
DAILY = "https://storage.data.gov.my/demography/births.csv"
GROUPS = {"overall": "All", "bumi_malay": "Malay", "bumi_other": "Other Bumiputera", "chinese": "Chinese",
          "indian": "Indian", "other_citizen": "Other citizens", "other_noncitizen": "Non-citizens"}
SEXES = {"both": "Total", "male": "Male", "female": "Female"}


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "DataHub (datahub.io)"})
    return urllib.request.urlopen(req, timeout=120).read().decode("utf-8-sig")


def write(name, header, rows):
    with open(DATA / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def yearly():
    r = csv.DictReader(io.StringIO(fetch(YEARLY)))
    assert r.fieldnames == ["date", "sex", "ethnicity", "abs", "rate"], r.fieldnames
    rec = {}
    for x in r:
        assert x["date"].endswith("-01-01"), x
        key = (int(x["date"][:4]), x["ethnicity"], x["sex"])
        assert key not in rec, key
        births = int(float(x["abs"])) if x["abs"] else None
        rec[key] = (births, x["rate"])
    years = sorted({k[0] for k in rec})
    assert years == list(range(2000, years[-1] + 1)) and years[-1] >= 2025, years
    assert set(rec) == {(y, g, s) for y in years for g in GROUPS for s in SEXES}, "group or sex list changed"
    for y in years:
        for g in GROUPS:
            both, male, female = (rec[y, g, s][0] for s in SEXES)
            if g not in ("other_citizen", "other_noncitizen"):
                assert both, (y, g)
            assert both is None or both == male + female, (y, g)
        parts = [rec[y, g, "both"][0] for g in GROUPS if g != "overall"]
        total = rec[y, "overall", "both"][0]
        assert sum(p or 0 for p in parts) <= total, y
        assert None in parts or sum(parts) == total, y
    write("births-by-ethnic-group.csv", ["year", "ethnic_group", "sex", "births", "birth_rate"],
          [[y, GROUPS[g], SEXES[s], "" if rec[y, g, s][0] is None else rec[y, g, s][0], rec[y, g, s][1]]
           for y in years for g in GROUPS for s in SEXES])
    print(f"yearly: {years[0]}-{years[-1]}, {len(rec)} rows")


def daily():
    try:
        text = fetch(DAILY)
    except (urllib.error.URLError, TimeoutError) as e:
        assert (DATA / "births-daily.csv").exists(), "no daily file and no earlier copy"
        print(f"WARNING: daily file not available ({e}); keeping the published copy")
        return
    r = csv.DictReader(io.StringIO(text))
    assert r.fieldnames == ["date", "state", "births"], r.fieldnames
    d = {}
    for x in r:
        if x["state"] != "Malaysia":  # the source says states may be added later
            continue
        day = date.fromisoformat(x["date"])
        assert day not in d, day
        d[day] = int(x["births"])
    days = sorted(d)
    assert days[0] == date(1920, 1, 1) and days[-1] >= date(2023, 7, 31), (days[0], days[-1])
    assert len(days) == (days[-1] - days[0]).days + 1, "missing days"
    write("births-daily.csv", ["date", "births"], [[x, d[x]] for x in days])

    # Dates whose day, month and two-digit year are the same number: 1/1/01 to 12/12/12.
    # Usual = median of the same weekday in the six weeks before and the six weeks after.
    rows = []
    for n in range(1, 13):
        x = date(2000 + n, n, n)
        usual = statistics.median(d[x + timedelta(weeks=k)] for k in range(-6, 7) if k)
        rows.append([x, f"{n}/{n}/{n:02d}", x.strftime("%A"), d[x], f"{usual:g}", round((d[x] / usual - 1) * 100, 1)])
    write("same-number-dates.csv", ["date", "short_date", "weekday", "births", "usual_births", "percent_above_usual"], rows)
    print(f"daily: {days[0]} to {days[-1]}, {len(days)} days")


if __name__ == "__main__":
    DATA.mkdir(exist_ok=True)
    yearly()
    daily()
