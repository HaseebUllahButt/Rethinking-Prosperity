"""Generate visualizations for the Societal Buffer filtering section.

Visuals created:
1. World map highlighting the 36 Societal Buffer countries
2. Bar chart of data coverage (number of core datasets per country)

Outputs are saved under figures/societal_buffer/.
"""

from pathlib import Path

import pandas as pd
import plotly.express as px

# ---------------------------------------------------------------------------
# Paths and core configuration
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "societal_buffer_v2"
FIG_DIR = BASE_DIR / "figures" / "societal_buffer"
FIG_DIR.mkdir(parents=True, exist_ok=True)

# Canonical list of Societal Buffer countries and ISO3 codes
SOCIETAL_BUFFER_COUNTRIES = [
    # South Asia (4)
    "Bangladesh", "India", "Pakistan", "Sri Lanka",
    # Southeast Asia (2)
    "Cambodia", "Philippines",
    # Sub-Saharan Africa (13)
    "Angola", "Botswana", "Cameroon", "Comoros", "Eswatini", "Ghana",
    "Kenya", "Mauritania", "Namibia", "Nigeria", "Zimbabwe",
    "Belize", "Ecuador", "Grenada", "Guatemala", "Guyana", "Haiti",
    "Honduras", "Jamaica", "Nicaragua", "Paraguay", "Suriname",
    # North Africa & Middle East (1)
    "Morocco",
    # Europe & Central Asia (3)
    "Bosnia and Herzegovina", "Georgia", "Montenegro",
    # East Asia & Pacific (4)
    "Fiji", "Mongolia", "Papua New Guinea", "Samoa",
]

ISO3_MAP = {
    "Bangladesh": "BGD",
    "India": "IND",
    "Pakistan": "PAK",
    "Sri Lanka": "LKA",
    "Cambodia": "KHM",
    "Philippines": "PHL",
    "Angola": "AGO",
    "Botswana": "BWA",
    "Cameroon": "CMR",
    "Comoros": "COM",
    "Eswatini": "SWZ",
    "Ghana": "GHA",
    "Kenya": "KEN",
    "Mauritania": "MRT",
    "Namibia": "NAM",
    "Nigeria": "NGA",
    "Zimbabwe": "ZWE",
    "Belize": "BLZ",
    "Ecuador": "ECU",
    "Grenada": "GRD",
    "Guatemala": "GTM",
    "Guyana": "GUY",
    "Haiti": "HTI",
    "Honduras": "HND",
    "Jamaica": "JAM",
    "Nicaragua": "NIC",
    "Paraguay": "PRY",
    "Suriname": "SUR",
    "Morocco": "MAR",
    "Bosnia and Herzegovina": "BIH",
    "Georgia": "GEO",
    "Montenegro": "MNE",
    "Fiji": "FJI",
    "Mongolia": "MNG",
    "Papua New Guinea": "PNG",
    "Samoa": "WSM",
}

# Core datasets used for coverage (7 sources)
CORE_DATASETS = {
    "maddison_gdp": {"file": "maddison_gdp.csv", "country_col": "Entity"},
    "maddison_population": {"file": "maddison_population.csv", "country_col": "name"},
    "oecd_wellbeing": {"file": "oecd_wellbeing_clean.csv", "country_col": "Reference_area"},
    "wdi_data": {"file": "wdi_data.csv", "country_col": "Country_Name"},
    "wpp_demographics": {"file": "wpp_demographics.csv", "country_col": "Location"},
    "wup_urbanization": {"file": "wup_urbanization.csv", "country_col": "Location"},
    "who_suicide": {"file": "who_suicide_rate.csv", "country_col": "Entity"},
}

# ---------------------------------------------------------------------------
# Helper: compute coverage (number of datasets in which each country appears)
# ---------------------------------------------------------------------------

def compute_coverage() -> pd.DataFrame:
    coverage = {c: 0 for c in SOCIETAL_BUFFER_COUNTRIES}

    for spec in CORE_DATASETS.values():
        path = DATA_DIR / spec["file"]
        if not path.exists():
            continue

        df = pd.read_csv(path, low_memory=False)
        col = spec["country_col"]
        if col not in df.columns:
            continue

        # Standardize strings
        values = set(str(v).strip() for v in df[col].dropna().unique())

        for country in SOCIETAL_BUFFER_COUNTRIES:
            if country in values:
                coverage[country] += 1

    rows = []
    for country in SOCIETAL_BUFFER_COUNTRIES:
        rows.append(
            {
                "Country": country,
                "ISO3": ISO3_MAP.get(country, None),
                "Datasets_Available": coverage[country],
                "Coverage_Percent": (coverage[country] / len(CORE_DATASETS)) * 100,
            }
        )

    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# Visualization 1: World map of Societal Buffer countries
# ---------------------------------------------------------------------------

def plot_world_map(df_cov: pd.DataFrame) -> None:
    fig = px.choropleth(
        df_cov,
        locations="ISO3",
        color="Datasets_Available",
        hover_name="Country",
        color_continuous_scale="Viridis",
        range_color=(0, len(CORE_DATASETS)),
        title="Societal Buffer Countries and Data Coverage",
    )
    fig.update_layout(coloraxis_colorbar_title="# Datasets")

    out_html = FIG_DIR / "societal_buffer_world_map.html"
    fig.write_html(out_html, include_plotlyjs="cdn")


# ---------------------------------------------------------------------------
# Visualization 2: Bar chart of coverage by country
# ---------------------------------------------------------------------------

def plot_coverage_bar(df_cov: pd.DataFrame) -> None:
    df_sorted = df_cov.sort_values("Datasets_Available", ascending=False)

    fig = px.bar(
        df_sorted,
        x="Country",
        y="Datasets_Available",
        text="Datasets_Available",
        title="Data Coverage for Societal Buffer Countries",
    )
    fig.update_layout(xaxis_title="Country", yaxis_title="# of Core Datasets")
    fig.update_traces(textposition="outside")

    out_html = FIG_DIR / "societal_buffer_coverage_bar.html"
    fig.write_html(out_html, include_plotlyjs="cdn")


def main() -> None:
    df_cov = compute_coverage()
    plot_world_map(df_cov)
    plot_coverage_bar(df_cov)


if __name__ == "__main__":
    main()
