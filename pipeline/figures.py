"""Draw the paper's figures from the panel and the saved results.

    python pipeline/figures.py
"""
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import analyse  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "paper" / "figures"
BLUE, ORANGE = "#257de0", "#f47230"
INK, GREY, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": GREY, "axes.edgecolor": AXIS,
    "xtick.color": GREY, "ytick.color": GREY, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlecolor": INK,
    "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True, "legend.frameon": False, "savefig.dpi": 300,
})


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def income_effects(r):
    """Figure 1. What a doubling of income goes with, between and within countries."""
    panels = [("log_suicide", "Suicide rate", "percent"), ("life_satisfaction", "Life satisfaction", "points, 0 to 10"),
              ("social_support", "Social support", "percentage points"), ("trust", "Trust in people", "percentage points"),
              ("negative_affect", "Negative feelings", "percentage points")]
    tests = [("between", "Between countries"), ("within", "Within countries"), ("long_change", "Long change")]
    main = {(x["outcome"], x["test"]): x for x in r["main"]}
    fig, axes = plt.subplots(1, 5, figsize=(10.5, 2.3), sharey=True)
    for ax, (y, title, unit) in zip(axes, panels):
        for i, (t, _) in enumerate(tests):
            m = main[y, t]
            ax.plot([m["low"], m["high"]], [2 - i] * 2, color=BLUE, lw=2, solid_capstyle="round")
            ax.plot(m["effect"], 2 - i, "o", ms=8, color=BLUE, mec="white", mew=1.5)
        ax.axvline(0, color=AXIS, lw=1, zorder=0)
        ax.set(title=title, xlabel=unit, ylim=(-0.6, 2.6), yticks=[2, 1, 0], yticklabels=[n for _, n in tests])
        ax.tick_params(length=0)
        ax.spines["left"].set_visible(False)
    fig.tight_layout(w_pad=1.5)
    save(fig, "fig1_income_effects")


def steady_series(d, y):
    """Yearly averages over countries seen in at least 12 of the years 2008 to 2023, gaps between surveys bridged by a line."""
    s = d[d.year.between(2008, 2023)].dropna(subset=[y])
    n = s.groupby("code").year.nunique()
    s = s[s.code.isin(n[n >= 12].index)]
    wide = s.pivot(index="year", columns="code", values=y).interpolate(limit_area="inside").dropna(axis=1)
    rich = d.drop_duplicates("code").set_index("code").income_group.reindex(wide.columns) == "High income"
    return {"High income": wide.loc[:, rich], "Other countries": wide.loc[:, ~rich]}


def tide(d):
    """Figure 2. Negative feelings and social support, same countries in every year."""
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.2))
    rows = []
    for ax, y, title in ((axes[0], "negative_affect", "Felt worry, sadness, anger yesterday (average, %)"),
                         (axes[1], "social_support", "Has someone to count on (%)")):
        for (name, w), colour in zip(steady_series(d, y).items(), (BLUE, ORANGE)):
            m, e = w.mean(axis=1), 1.96 * w.std(axis=1) / np.sqrt(w.shape[1])
            ax.fill_between(m.index, m - e, m + e, color=colour, alpha=0.12, lw=0)
            ax.plot(m.index, m, color=colour, lw=2, label=f"{name} ({w.shape[1]})")
            rows += [{"outcome": y, "group": name, "countries": w.shape[1], "year": t, "mean": v} for t, v in m.items()]
        ax.set_title(title)
        ax.grid(axis="y")
        ax.tick_params(length=0)
        ax.set_xticks([2008, 2011, 2014, 2017, 2020, 2023])
        ax.legend(loc="best", labelcolor=INK)
    fig.tight_layout(w_pad=2.5)
    save(fig, "fig2_shared_trend")
    pd.DataFrame(rows).to_csv(ROOT / "results" / "fig2_series.csv", index=False)


def countries(d):
    """Figure 3. Each country's income growth against its change in negative feelings."""
    c = analyse.changes(d, "negative_affect")
    c["x"], c["y"] = 100 * (np.exp(c.dx / c.span * 10) - 1), c.dy / c.span * 10
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    for name, part, colour in (("High income", c[c.income_group == "High income"], BLUE), ("Other countries", c[c.income_group != "High income"], ORANGE)):
        ax.scatter(part.x, part.y, s=42, color=colour, edgecolor="white", linewidth=1, label=f"{name} ({len(part)})")
    ax.axhline(0, color=AXIS, lw=1, zorder=0)
    ax.axvline(0, color=AXIS, lw=1, zorder=0)
    pick = pd.concat([c.nlargest(3, "y"), c.nsmallest(3, "y"), c.nlargest(2, "x"), c.nsmallest(2, "x"),
                      c[c.code == "IND"]]).drop_duplicates("code")
    short = {"Syrian Arab Republic": "Syria", "Venezuela, RB": "Venezuela", "Congo, Rep.": "Congo", "Yemen, Rep.": "Yemen", "Congo, Dem. Rep.": "DR Congo"}
    for r in pick.itertuples():
        right = r.x > c.x.quantile(0.97)
        ax.annotate(short.get(r.country, r.country), (r.x, r.y), xytext=(-7 if right else 7, -11 if r.code == "SRB" else 4), textcoords="offset points",
                    ha="right" if right else "left", fontsize=8, color=INK)
    ax.set(xlabel="Income growth per ten years (%)", ylabel="Change in negative feelings per ten years\n(percentage points)")
    ax.grid(True)
    ax.tick_params(length=0)
    ax.legend(loc="upper right", labelcolor=INK)
    save(fig, "fig3_countries")


def same_income(r):
    """Figure 4. Change per ten years at the same income, rich and other countries."""
    panels = [("log_suicide", "Suicide rate", "percent"), ("life_satisfaction", "Life satisfaction", "points, 0 to 10"),
              ("social_support", "Social support", "percentage points"), ("negative_affect", "Negative feelings", "percentage points")]
    t = {(x["outcome"], x["sample"]): x for x in r["shared_trend"]}
    names = [("all", "All countries"), ("high income", "High income"), ("other", "Other countries"), ("before 2020", "Before 2020"),
             ("same countries throughout", "Same countries\nthroughout")]
    fig, axes = plt.subplots(1, 4, figsize=(9.6, 2.9), sharey=True)
    for ax, (y, title, unit) in zip(axes, panels):
        for i, (s, _) in enumerate(names):
            m = t[y, s]
            ax.plot([m["low"], m["high"]], [4 - i] * 2, color=BLUE, lw=2, solid_capstyle="round")
            ax.plot(m["effect"], 4 - i, "o", ms=8, color=BLUE, mec="white", mew=1.5)
        ax.axvline(0, color=AXIS, lw=1, zorder=0)
        ax.set(title=title, xlabel=unit, ylim=(-0.6, 4.6), yticks=range(4, -1, -1), yticklabels=[n for _, n in names])
        ax.tick_params(length=0)
        ax.spines["left"].set_visible(False)
    fig.tight_layout(w_pad=1.5)
    save(fig, "fig4_same_income")


def same_people(r):
    """Figure 5. Change in distress for people whose money situation changed, by country."""
    t = pd.DataFrame(r["countries"])
    pooled = {x["test"]: x for x in r["links"]}
    order = t[t.test == "money_worse"].sort_values("gdp_pc_ppp").code.tolist()
    names = t.drop_duplicates("code").set_index("code").country.replace({"Hong Kong SAR, China": "Hong Kong", "Egypt, Arab Rep.": "Egypt"})
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 5.6), sharey=True)
    for ax, (test, title, colour) in zip(axes, (("money_worse", "Moved into money difficulty", ORANGE), ("money_better", "Moved out of money difficulty", BLUE))):
        s = t[t.test == test].set_index("code")
        for i, c in enumerate(order):
            ax.plot([s.effect[c] - 1.96 * s.se[c], s.effect[c] + 1.96 * s.se[c]], [i + 1.5] * 2, color=colour, lw=1.6, alpha=0.55, solid_capstyle="round")
            ax.plot(s.effect[c], i + 1.5, "o", ms=6, color=colour, mec="white", mew=1)
        m = pooled[test]
        ax.plot([m["low"], m["high"]], [0, 0], color=INK, lw=2.4, solid_capstyle="round")
        ax.plot(m["effect"], 0, "D", ms=7, color=INK, mec="white", mew=1)
        ax.axvline(0, color=AXIS, lw=1, zorder=0)
        ax.set(title=title, xlabel="change in distress, 0 to 12", yticks=[0, *(i + 1.5 for i in range(len(order)))], yticklabels=["All together", *names[order]], ylim=(-0.8, len(order) + 1.2))
        ax.tick_params(length=0)
        ax.spines["left"].set_visible(False)
    fig.tight_layout(w_pad=1.5)
    save(fig, "fig5_same_people")


if __name__ == "__main__":
    import json
    results = json.loads((ROOT / "results" / "results.json").read_text())
    panel = analyse.load()
    income_effects(results)
    tide(panel)
    countries(panel)
    same_income(results)
    same_people(json.loads((ROOT / "results" / "people.json").read_text()))
