"""Pull the few tables the study needs out of the two very large archives.

    python pipeline/extract.py [folder with the zip files]

Uses only the standard library. Writes small CSV files next to the archives.
"""
import csv
import io
import sys
import zipfile
from pathlib import Path

RAW = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "data" / "raw"

WDI = {
    "NY.GDP.PCAP.PP.KD": "gdp_pc_ppp",
    "NY.GDP.PCAP.KD": "gdp_pc_usd",
    "NY.GNP.PCAP.PP.KD": "gni_pc_ppp",
    "NE.CON.PRVT.PC.KD": "consumption_pc",
    "SH.STA.SUIC.P5": "suicide_crude",
    "SP.DYN.TFRT.IN": "fertility",
    "SP.DYN.LE00.IN": "life_expectancy",
    "SP.URB.TOTL.IN.ZS": "urban_share",
    "SL.UEM.TOTL.ZS": "unemployment",
    "SI.POV.GINI": "gini",
    "SH.XPD.GHED.GD.ZS": "public_health_spend",
    "SH.XPD.OOPC.CH.ZS": "out_of_pocket_health",
    "SE.XPD.TOTL.GD.ZS": "education_spend",
    "SH.MED.BEDS.ZS": "hospital_beds",
    "SP.DYN.IMRT.IN": "infant_mortality",
    "VC.IHR.PSRC.P5": "homicide",
    "SH.ALC.PCAP.LI": "alcohol",
    "IT.NET.USER.ZS": "internet_users",
    "SL.TLF.CACT.FE.ZS": "female_labour",
    "SP.POP.TOTL": "population",
    "SP.POP.65UP.TO.ZS": "share_65_plus",
}
WID = {
    ("shweal992j", "p90p100"): "wealth_top10",
    ("shweal992j", "p99p100"): "wealth_top1",
    ("sptinc992j", "p90p100"): "income_top10",
    ("sptinc992j", "p99p100"): "income_top1",
}


def text(archive, name):
    return io.TextIOWrapper(archive.open(name), encoding="utf-8-sig", newline="")


def wdi():
    with zipfile.ZipFile(RAW / "WDI_CSV.zip") as z, (RAW / "wdi_selected.csv").open("w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["code", "year", "indicator", "value"])
        found = set()
        rows = csv.reader(text(z, "WDICSV.csv"))
        years = next(rows)[4:]
        for row in rows:
            name = WDI.get(row[3])
            if name:
                found.add(name)
                out.writerows([row[1], y, name, v] for y, v in zip(years, row[4:]) if v)
        if missing := set(WDI.values()) - found:
            raise SystemExit(f"World Bank file no longer has: {sorted(missing)}")
        with (RAW / "wdi_countries.csv").open("w", newline="") as g:
            meta = csv.writer(g)
            meta.writerow(["code", "country", "region", "income_group"])
            for r in csv.DictReader(text(z, "WDICountry.csv")):
                if r["Region"]:  # totals such as World and Arab World have no region
                    meta.writerow([r["Country Code"], r["Table Name"], r["Region"], r["Income Group"]])


def wid():
    with zipfile.ZipFile(RAW / "wid_all_data.zip") as z, (RAW / "wid_selected.csv").open("w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["iso2", "year", "indicator", "value"])
        n = 0
        for name in sorted(z.namelist()):
            if not name.split("/")[-1].startswith("WID_data_"):
                continue
            for r in csv.DictReader(text(z, name), delimiter=";"):
                key = WID.get((r["variable"], r["percentile"]))
                if key and r["value"]:
                    out.writerow([r["country"], r["year"], key, r["value"]])
                    n += 1
        if not n:
            raise SystemExit("No inequality rows found: the WID file layout changed")


if __name__ == "__main__":
    {"wdi": wdi, "wid": wid}[sys.argv[2]]() if len(sys.argv) > 2 else (wdi(), wid())
