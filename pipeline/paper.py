"""Fill the numbers into paper/paper.template.md and make the PDF, Word and LaTeX files.

    python pipeline/paper.py

A tag looks like {{main:trust,within|effect|1}}: results table, row, column, decimals.
Inside a row name a semicolon stands for a comma. An unknown tag stops the run.
"""
import json
import re
import shutil
import subprocess
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
PAPER = ROOT / "paper"
R = json.loads((ROOT / "results" / "results.json").read_text())
for part in ("causes", "people"):
    R |= {f"{part}_{k}": v for k, v in json.loads((ROOT / "results" / f"{part}.json").read_text()).items()}
R["people_size"] = [{"what": "all", **R["people_size"][0]}]
KEYS = {"main": ["outcome", "test"], "paradox": ["outcome"], "shared_trend": ["outcome", "sample"], "groups": ["outcome", "group"],
        "who_carries_it": ["outcome", "model", "term"], "checks": ["outcome", "check"], "own_trends": ["outcome"],
        "good_and_bad_years": ["outcome", "term"], "strain": ["outcome", "strain"],
        "trend_checks": ["outcome", "sample"], "strain_surveyed": ["outcome"], "long_full": ["outcome"],
        "by_income": ["outcome", "group"], "strain_joint": ["outcome", "term"], "causes_links": ["outcome", "measure"],
        "causes_checks": ["measure", "check"], "causes_explained": ["sample", "held_fixed"], "causes_coverage": ["group", "heavy"], "causes_added_later": ["measure", "check"],
        "people_links": ["test"], "people_checks": ["test", "check"], "people_added_later": ["test", "check"], "people_by_income": ["test"],
        "people_other_way": ["test"], "people_sample": ["code"], "people_size": ["what"]}
NAMES = {"log_suicide": "Suicide rate (%)", "life_satisfaction": "Life satisfaction (0 to 10)", "social_support": "Social support (points)",
         "trust": "Trust (points)", "negative_affect": "Negative feelings (points)", "one_person_households": "One-person households (points)",
         "marriage_rate": "Marriages per 1,000", "divorce_rate": "Divorces per 1,000", "fertility": "Births per woman"}


def number(v, digits):
    text = f"{v:,.{digits}f}"
    if float(text.replace(",", "")) == 0:
        text = text.lstrip("-")
    return text.replace("-", "\u2212")


def interval(r, digits):
    return f"{number(r['low'], digits)} to {number(r['high'], digits)}"


def row(table, names):
    found = [r for r in R[table] if [str(r[k]) for k in KEYS[table]] == names]
    if len(found) != 1:
        raise SystemExit(f"No single row for {table} {names}")
    return found[0]


def fill(match):
    parts = match[1].split("|")
    table, _, names = parts[0].partition(":")
    r = row(table, [n.replace(";", ",") for n in names.split(",")])
    digits, how = int(parts[2]), parts[3] if len(parts) > 3 else ""
    if parts[1] == "ci":
        return interval(r, digits)
    if parts[1] in ("raw", "region"):
        return interval({"low": r[parts[1] + "_low"], "high": r[parts[1] + "_high"]}, digits)
    v = r[parts[1]]
    if parts[1] in ("p", "q") and v < 0.001:
        return "0.001 or less"
    return number(abs(v) if how == "abs" else 100 * v if how == "pct" else v, digits)


def table(rows, head, caption, tag, widths, left=1):
    """Widths are relative. The first columns, as many as `left` says, are left aligned."""
    rule = [":" + "-" * (w * 3) if i < left else "-" * (w * 3) + ":" for i, w in enumerate(widths)]
    lines = ["| " + " | ".join(head) + " |", "|" + "|".join(rule) + "|"]
    lines += ["| " + " | ".join(map(str, r)) + " |" for r in rows]
    return "\n".join(lines) + f"\n\n: {caption} {{#tbl:{tag}}}\n"


def p_text(v):
    return "<0.001" if v < 0.001 else f"{v:.3f}"


def main_table():
    rows = []
    for y, name in NAMES.items():
        r = row("main", [y, "within"])
        d = 1 if y in ("log_suicide", "social_support", "trust", "negative_affect", "one_person_households") else 2
        rows.append([name, number(row("main", [y, "between"])["effect"], d), number(r["effect"], d), interval(r, d), p_text(r["q"]), r["countries"], f"{r['rows']:,}"])
    return table(rows, ["Outcome", "Between", "Within", "95% CI", "q", "Countries", "Rows"],
                 "Change in each outcome for a doubling of income. The interval, q value and counts are for the within-country test. The first four outcomes are the main ones.", "main", [15, 8, 7, 11, 7, 9, 7])


def strain_table():
    kinds = {"unemployment": "Unemployment", "log_house_price": "House price to income", "household_debt": "Household debt", "gini": "Income inequality", "wealth_top10": "Wealth share of top 10%"}
    ys = ["log_suicide", "life_satisfaction", "social_support", "trust", "negative_affect"]
    rows = []
    for z, name in kinds.items():
        cells = []
        for y in ys:
            r = row("strain", [y, z])
            cells.append(number(r["effect"], 2) + ("*" if r["q"] < 0.05 else ""))
        rows.append([name, *cells])
    return table(rows, ["Strain", "Suicide (%)", "Life satisfaction", "Social support", "Trust", "Negative feelings"],
                 "Change in each outcome for one typical within-country rise in each strain, at the same income. A star marks q below 0.05.", "strain", [12, 8, 9, 9, 7, 10])


def where_table():
    names = {"all": "All countries", "Low income": "Low income", "Lower middle income": "Lower middle income", "Upper middle income": "Upper middle income", "High income": "High income",
             **{f"only {r}": r for r in ("East Asia & Pacific", "Europe & Central Asia", "Latin America & Caribbean", "Middle East & North Africa", "South Asia", "Sub-Saharan Africa")}}
    rows = []
    for key, name in names.items():
        n, s = (row("trend_checks", [y, key]) for y in ("negative_affect", "social_support"))
        rows.append([name, n["countries"], number(n["effect"], 1), interval(n, 1), number(s["effect"], 1), interval(s, 1)])
    return table(rows, ["Group", "Countries", "Negative feelings", "95% CI", "Social support", "95% CI"],
                 "Change per ten years at the same income, in percentage points, by today's World Bank income group and by region.", "where", [13, 8, 9, 10, 9, 10])


def causes_table():
    names = {"negative_affect": "Negative feelings (points)", "log_suicide": "Suicide rate (%)", "life_satisfaction": "Life satisfaction (0 to 10)",
             "social_support": "Social support (points)", "trust": "Trust (points)"}
    rows = []
    for y, name in names.items():
        c, f = (row("causes_links", [y, m]) for m in ("conflict", "food_rise"))
        rows.append([name, *(v for r in (c, f) for v in (number(r["effect"], 2), interval(r, 2), p_text(r["q"])))])
    return table(rows, ["Outcome", "Conflict", "95% CI", "q", "Food prices", "95% CI", "q"],
                 "Change in each outcome for one typical within-country rise in conflict deaths or in food prices, at the same income.", "causes", [14, 7, 11, 6, 7, 11, 6])


def people_table():
    names = {"money_worse": "Moved into money difficulty", "money_better": "Moved out of money difficulty", "job_lost": "Lost a job",
             "job_found": "Found a job", "support_fell": "Support fell by 3 points"}
    rows = []
    for t, name in names.items():
        r = row("people_links", [t])
        same = r["countries_above_zero"] if r["effect"] > 0 else r["countries"] - r["countries_above_zero"]
        changed = "" if t == "support_fell" else f"{r['changed']:,}"
        rows.append([name, number(r["effect"], 2), interval(r, 2), p_text(r["q"]), f"{same} of {r['countries']}", changed, f"{r['people']:,}"])
    return table(rows, ["Change", "Distress", "95% CI", "q", "Same sign", "Changed", "People"],
                 "Change in distress (0 to 12) for people whose life changed between the two rounds. Same sign counts the countries that agree with the joint result.", "people", [15, 7, 11, 7, 8, 8, 8])


def data_table():
    c = pd.read_csv(ROOT / "data" / "COVERAGE.csv").set_index("variable")
    use = [("gdp_pc_ppp", "GDP per person", "World Bank"), ("suicide", "Suicide, estimated", "WHO Global Health Observatory"),
           ("suicide_registered", "Suicide, registered deaths", "WHO Mortality Database"), ("life_satisfaction", "Life satisfaction", "World Happiness Report"),
           ("social_support", "Social support", "World Happiness Report"), ("negative_affect", "Negative feelings", "World Happiness Report"),
           ("trust", "Trust", "World and European Values Surveys"), ("one_person_households", "One-person households", "UN and national statistics"),
           ("household_debt", "Household debt", "Bank for International Settlements"), ("house_price_to_income", "House price to income", "OECD"),
           ("gini", "Income inequality (Gini)", "World Bank"), ("wealth_top10", "Wealth share of top 10%", "World Inequality Database"),
           ("unemployment", "Unemployment", "World Bank"), ("conflict_deaths", "Conflict deaths", "Uppsala Conflict Data Program"),
           ("food_prices", "Food prices", "FAO")]
    rows = [[n, s, c.countries[v], f"{c['first'][v]} to {c['last'][v]}"] for v, n, s in use]
    return table(rows, ["Measure", "Source", "Countries", "Years"], "Data sources and coverage in the merged table.", "data", [15, 19, 8, 9], left=2)


def references(text):
    """Number figures and tables in order of appearance, then replace the pointers."""
    for kind, word in (("fig", "Figure"), ("tbl", "Table")):
        for i, tag in enumerate(re.findall(rf"\{{#{kind}:(\w+)", text), 1):
            text = re.sub(rf"@{kind}:{tag}\b", f"{word} {i}", text)
    if left := re.findall(r"@(?:fig|tbl):\w+", text):
        raise SystemExit(f"Pointers to nothing: {left}")
    text = re.sub(r"^: (.*) \{#tbl:\w+\}$", r": \1", text, flags=re.M)
    return re.sub(r"\{#fig:\w+( [^}]*)?\}", lambda m: "{" + m[1].strip() + "}" if m[1] else "", text)


def main():
    text = (PAPER / "paper.template.md").read_text()
    for name, make in (("data", data_table), ("main", main_table), ("strain", strain_table), ("where", where_table), ("causes", causes_table), ("people", people_table)):
        text = text.replace("{{TABLE " + name + "}}", make())
    removed = pd.read_csv(ROOT / "data" / "REMOVED.csv").groupby("reason").size()
    for tag, reason in (("REMOVED", "impossible value"), ("FORECASTS", "UN forecast"), ("GUESSED", "no survey in or around this year")):
        text = text.replace("{{" + tag + "}}", f"{removed[reason]:,}")
    text = references(re.sub(r"\{\{([^}]+)\}\}", fill, text))
    (PAPER / "paper.md").write_text(text)
    common = ["pandoc", "paper.md", "--citeproc", "--number-sections", "-s"]
    subprocess.run([*common, "-o", "paper.docx"], cwd=PAPER, check=True)
    subprocess.run([*common, "-o", "paper.tex"], cwd=PAPER, check=True)
    typst = shutil.which("typst") or ROOT / ".tools" / "typst"
    page = ["-V", "papersize=a4", "-V", "fontsize=10.5pt"]
    subprocess.run([*common, *page, "-t", "typst", "-o", "paper.typ"], cwd=PAPER, check=True)
    subprocess.run([str(typst), "compile", "paper.typ", "paper.pdf"], cwd=PAPER, check=True)
    (PAPER / "paper.typ").unlink()


if __name__ == "__main__":
    main()
