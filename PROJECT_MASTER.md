# WDI Consumerism & Well-being Project: Comprehensive Master Guide

**Last Updated:** December 9, 2025  
**Status:** Data Processing Complete & Analysis Pipeline Active  
**Core Thesis:** Post-WWII consumerism created material prosperity but declined mental health and eroded social cohesion, with effects varying by country typology.

---

## 📋 TABLE OF CONTENTS

1. [Project Purpose & Research Question](#i-project-purpose--research-question)
2. [Data Processing Completion Report](#ii-data-processing-completion-report)
3. [Comprehensive File Inventory](#iii-comprehensive-file-inventory)
4. [Data Sources & Citations](#iv-data-sources--citations)
5. [Running Guide: How to Execute](#v-running-guide-how-to-execute)
6. [Data Processing Workflows](#vi-data-processing-workflows)
7. [Project Strengths & Limitations](#vii-project-strengths--limitations)
8. [Next Steps Roadmap](#viii-next-steps-roadmap)

---

## 📊 I. PROJECT PURPOSE & RESEARCH QUESTION

### Core Thesis
Between 1950-2023, wealthy nations experienced a **Prosperity Paradox**:
- Material GDP per capita **tripled** (3x growth)
- Mental health metrics **stagnated or declined** (suicide rates flat/rising)
- Social cohesion **fractured** (family atomization, trust erosion, inequality explosion)
- Yet **NOT uniform** across all nations—some country groups show different patterns.

### Research Framework: 5 Country Groups

Your PCA analysis identified **5 distinct country archetypes** that experienced consumerism differently:

| Group | Characteristics | N Countries | Example Countries |
|-------|-----------------|-------------|-------------------|
| **High Cost Cap** | High GDP, low institutions, low social cohesion | 50 | USA, Australia, Argentina |
| **Traditional** | Low GDP, low institutions, high social cohesion | 83 | India, Nigeria, Kenya, Afghanistan |
| **Nordic Paradox** | High GDP, high institutions, high suicide rates | 22 | Sweden, Austria, Belgium, Denmark |
| **Developmental Strain** | Rapid modernization, mixed outcomes | 22 | China, Vietnam, Poland, Chile |
| **Ideal** | High GDP, high institutions, high social cohesion | 12 | New Zealand, Singapore, Costa Rica |

### Analytical Structure
```
LEVEL 1: GLOBAL ANALYSIS
├─ Trends: GDP ↑, suicide →, inequality ↑, family breakdown →
├─ Correlations: Which indicators move together?
└─ Global patterns: Universal story or hidden divergence?

LEVEL 2: GROUP-WISE ANALYSIS
├─ Within "High Cost Cap": Does same group show different patterns?
├─ Within "Traditional": Are traditional societies converging on modern problems?
├─ Within "Nordic Paradox": Why is suicide rising despite prosperity?
└─ Within each group: Internal homogeneity vs outliers

LEVEL 3: GROUP COMPARISON ANALYSIS
├─ Statistical tests: Do groups significantly differ? (ANOVA/Kruskal-Wallis)
└─ Mechanisms: Which pathways differ across groups?

LEVEL 4: SYNTHESIS & NARRATIVE
├─ Why do groups differ? (institutional quality? social values? history?)
└─ Policy implications: What does each group need?
```

---

## ✅ II. DATA PROCESSING COMPLETION REPORT

**Report Date:** December 9, 2025  
**Project Status:** Data processing completed across 9 analytical modules  
**Total Files Processed:** 538 source files  
**Processed Output:** 21 cleaned datasets (~50 MB)

**Executive Summary:**
Over 1.5 GB of raw data from 8 international sources has been processed into 21 analysis-ready datasets totaling ~50 MB, covering 288 countries across 1950-2023.

**Key Achievements:**
- ✅ **9 analytical modules fully processed** (GDP, GNI, WDI, Suicide, WVS, Inequality, Urban, OECD, PCA)
- ✅ **46 data processing scripts executed**
- ✅ **17 analytical notebooks completed**
- ✅ **Country classification system implemented** (5 groups, 190 countries)
- ✅ **Time-series data standardized** (1950-2023 standardized to ISO3 codes)

---

## 📁 III. COMPREHENSIVE FILE INVENTORY

### 🏠 Root & Supporting Files
- `.git/` & `.gitignore` guard the git history and workspace ignores.
- `.venv/` stores the local Python environment used across scripts.
- `ANALYTICAL_GAPS.md` catalogs remaining data issues.
- `PROJECT_MASTER.md` (this document) now becomes the central index of every script, dataset, and visualization in the repo.
- `requirements.txt` freezes the pandas/matplotlib/scikit-learn stack.
- `scripts/` houses coordination helpers:
	- `GLOBAL_analysis.py` generates pan-global trendlines, correlation matrices, and baseline dashboards.
	- `extract_extra_wdi.py` extracts supplemental WDI series when the baseline panels lack an indicator.
	- `scripts/data/` caches shared CSVs (`global_suicide_timeseries.csv`, `merged_country_data.csv`, `merged_data.csv`, `wdi_extra_timeseries.csv`) that feed more specialized modules.
- `Complete/` is the main module hub (see the breakdown below).
- `_archive/` preserves legacy guides, wikis, and the `PROJECT_COMPLETE.md` deliverable.
- `data/` links to the curated and raw datasets used by the pipeline (see the dedicated data inventory section below).
- `outputs/` collects the public PNGs (global, HCC, DS) produced by the analysis scripts.


### 🧭 Complete Module Directory Breakdown

#### Complete/GDP/
- `README.md` explains the GDP-focused thesis and links to the other modules.
- `run.sh` reruns the GDP module in a single command.
- `scripts/` provides the analysis entry points:
	- `gdp_eda.py` produces GDP-per-capita and growth-rate figures.
	- `gdp_eda_comprehensive.py` stitches together the transitional growth story.
	- `gdp_eda_part2.py` extends the trendlines into inequality in a second wave.
	- `inject_eda.py` helps sync the GDP-derived outputs with downstream modules.
- `data/merged_country_data.csv` and `data/pop_long.csv` hold the cleaned GDP+population panels that many modules reuse.
- `notebooks/EDA.ipynb` documents the interactive exploration of GDP trajectories.
- `outputs/` archives ~15 PNGs (e.g., `1_global_economic_trends.png`, `3_richest_per_region.png`, `5_growth_rates_2000_2020.png`) plus summaries like `countries_latest_year.csv` and `regional_statistics.csv`.

#### Complete/GNI/
- `README.md` anchors the PPP-vs-Atlas storyline.
- `scripts/` contains `preprocess_gni.py` and `inject_eda.py`, which clean PPP/Atlas series and push aggregated GNI tables out to the repo.
- `data/` keeps the derived `GNI_Atlas_processed.csv`, `GNI_PPP_processed.csv`, and the merged comparison `GNI_merged.csv`.
- `outputs/` stores comparative PNGs such as `01_income_distribution.png`, `7_gni_ppp_vs_atlas_comparison.png`, and `8_gni_temporal_distribution.png`.
- `processed/` is reserved for intermediary scratch files (currently empty but reserved for automated pipelines).

#### Complete/WDI/
- `README.md`, `README_EDA.md`, and `WDIEDA.md` describe the institutional indicator stack and analysis workflow.
- `scripts/` holds helper tooling like `check_wdi_availability.py`, `search_wdi_codes.py`, and `data_processing.py`, which clean the master WDI download and export the 5 institutional indicators.
- `run.sh` launches the WDI preprocessing pipeline; `notebooks/` contains exploratory `notebooks/` of life expectancy vs institutional quality (`WDIEDA.md` cross-linking the same logic).
- `data/` collates the cleaned CSVs (`WDI_cleaned_interpolated.csv`, `WDI_long_format.csv`) plus quality logs and charts (`WDI_indicator_quality.csv`, `WDI_regional_analysis.png`).
- `outputs/` holds the two distilled visuals `1_economic_development_analysis.png` and `2_social_development_analysis.png` that feed into the story.

#### Complete/WVS/
- `README.md` and `run.sh` document how we sample the World Values Survey to 40 context countries.
- `wvs_eda.py`, `hanji.py`, `check_countries.py`, `check_wvs.py`, and the `scripts/` helpers manage data pulls, quality checks, and the `valence`-driven analysis.
- `data/` stores the language-cleaned tables (`WVS_English_Labels.csv`), filtered subsets, and the core `wvs_subset.csv` used in stress models.
- `outputs/` includes eight PNGs (`01_data_overview.png` through `08_response_distributions.png`) plus `wvs_country_summary.csv/stream` for reporting.

#### Complete/WealthInequality/
- `README.md` frames how wealth shares became the inequality backbone of the thesis.
- `run.sh` executes `wealth_ineq_pca_analysis.py` and `create_visualizations.py`, which produce figures like `viz_01_group_comparison.png` and `widEDA_05_distribution.png` and update `integrated_inequality_data.csv`.
- `scripts/` contains `inject_eda.py`, `process_wid.py`, and `run_processing.sh` that clean WID tables and calculate working-age Gini series.
- `data/` keeps the cleaned `wealth_inequality.csv`, `wid_pca_analysis_results.csv`, and `working_age_gini.csv`.
- `outputs/` houses a complete gallery of inequality visuals (`01_global_inequality_distributions.png`, `viz_02_full_ranking.png`, etc.).

#### Complete/OECD/
- `README.md` explains how the OECD domain data (housing, work hours, health) close the loop on the high-cost capitalism narrative.
- `run.sh` + `scripts/inject_eda.py` refresh the household debt/hours tables.
- `data/` stores `debt_household.csv` and the processed snapshots.
- `outputs/` records seven PNGs that trace housing strain, time poverty, and stress (used in the high-cost capital story).

#### Complete/Urban/
- `README.md` and `run.sh` orchestrate urbanization modeling from the UN’s DEGURBA maps.
- `data/` highlights `DEBRUGAUrban.csv`, `urbanWUP.csv`, `urban_national_timeseries.csv`, and `urban_timeseries.csv` for national/regional panels.
- `outputs/` captures eight web-ready visuals (`urban_share_2023_map.html`, `urbanization_progress_scatter.png`, etc.) explaining metropolitan expansion.
- `scripts/inject_eda.py` provides consistency checks for the urban datasets.

#### Complete/PCA/
- `README.md` and `run.sh` describe the PCA-driven country typology.
- `scripts/run_pca.py` ingests `data/child_poverty.csv`, `analysis_results.csv`, and the classification tables (`global_classification_refined.csv`, `developmental_strain.csv`, etc.) to assign every country a group.
- `data/` stores those classification CSVs and the `merged_data.csv` snapshot that downstream modules share.
- `outputs/` hosts dozens of summary visuals (`country_grouping.png`, `category_distribution.png`) plus the supplementary `fertility_vs_workhours.png` and a `visualizations/` subfolder.

#### Complete/HighCostCapitalism/
- `README.md` explains the “High Cost Capitalism” group findings.
- `scripts/HIGH_COST_analysis.py` builds all within-group visualizations (correlation matrices, radar charts, housing stress, and so on) using processed datasets from `data/processed`.
- `data/` and `outputs/` are intentionally empty placeholders, keeping all exports in the root `outputs/hcc/` folder.

#### Complete/DevelopmentalStrain/
- `README.md` & `run.sh` describe the DS workflow, which is now powered by `scripts/DEVELOPMENTAL_STRAIN_analysis.py`.
- The analysis script merges snapshots from `data/processed/` with GDP and classification metadata, generating DS-specific visual panels saved to `outputs/stress/` along with `data/ds_distinct_characteristics.json` and `data/hcc_distinct_characteristics.json` for storylines. `data/` and `outputs/` remain empty shells so that all images live in the shared `outputs/stress/` directory.

#### Complete/Suicide/
- `README.md` frames the suicide time-series story.
- `scripts/inject_eda.py` recalculates the clusters reported in the outputs.
- `data/global_suicide_timeseries.csv` is the cleaned WHO/GBD panel.
- `outputs/` holds the seven visuals (`01_global_trends.png`, `04_cluster_totals.png`, etc.).

#### Complete/WDI & Others (Summary)
- `Complete/scripts/assign_regions.py` and the `Complete/scripts/utils/` helpers (`check_*` scripts, `debug_data.py`, `inspect_data.py`, etc.) enforce data hygiene, indicator coverage, and classification sanity across modules. They reference `complete/outputs/classifications/` for templates such as `country_classification.csv` and `supplementary_5category.csv`.

### 🧮 Data & JSON Assets
- `data/manual/child_poverty.csv` is the single bespoke CSV describing poverty headcounts.
- `data/processed/` contains the cleansed, normalized datasets used by every analysis module:
	- `merged_data.csv` and `merged_country_data.csv` (global snapshots)
	- `global_classification*.csv` and `country_classification*.csv` (group assignments)
	- `urban_national_timeseries.csv`, `urban_timeseries.csv`, `global_suicide_timeseries.csv`
	- `developmental_strain.csv`, `wealth_inequality.csv`, `working_age_gini.csv`, `child_poverty.csv`, `additional_indicators.csv`, `analysis_results.csv`
	- `PCA/` subfolder duplicates refined classification tables for module-sharing.
- `data/raw/` holds the untouched downloads (WDI, WVS, WID zips) that feed the cleaning scripts; it is left untouched here but can be inspected when rebuilding a dataset.
- `data/ds_distinct_characteristics.json` and `data/hcc_distinct_characteristics.json` are the JSON narratives generated by the DS and HCC scripts describing group traits.

### 🖼️ Outputs & Archives
- `outputs/global/` holds the global analysis PNGs (`gdp_suicide_scatter.png`, `global_correlation_matrix.png`, etc.).
- `outputs/hcc/` stores the high-cost capitalism series (`03_hcc_within_group_suicide.png`, `09_hcc_housing_crisis.png`, … `12_hcc_within_clustering.png`).
- `outputs/stress/` captures the developmental strain visuals and rankings, numbering 13+ PNGs (`01_ds_rapid_growth.png`, `05_ds_housing_longevity.png`, `13_ds_demographic_future.png`) plus the `01_hcc_group_trends.png` cross-group reference.
- `Complete/outputs/visualizations/` provides the shared visual library generated by the modules (e.g., `category_distribution.png`, `7_asia_vs_europe.png`, and the `supplementary/` fertility visuals).
- `Complete/outputs/classifications/` keeps canonical classification files (`country_classification.csv`, `global_classification.csv`, `supplementary_5category.csv`) used for downstream joins.
- `Complete/outputs/reports/` currently stays empty but is reserved for textual summaries derived during synthesis.
- `_archive/` preserves dated references like `PROJECT_COMPLETE.md`, `PROJECT_GUIDE.md`, `COMPREHENSIVE_DATA_INVENTORY.md`, and the historical README/notes.

---

## 📚 IV. DATA SOURCES & CITATIONS

### 1. World Bank - World Development Indicators (WDI)
- **File:** `WDICSV.csv` (189 MB)
- **Coverage:** 1,440+ indicators, 1960-2023
- **Used For:** Health expenditure, education, unemployment, hospital beds
- **Citation:** World Bank. (2023). World Development Indicators.

### 2. World Values Survey (WVS)
- **File:** `WVS.csv` (1.38 GB)
- **Coverage:** 120+ countries, Waves 1-7 (1981-2022)
- **Used For:** Family importance, trust, life satisfaction, political values
- **Citation:** Haerpfer, C. et al. (2022). World Values Survey Time-Series (1981-2022).

### 3. World Inequality Database (WID)
- **File:** `wid_all_data/` (5.7 GB raw)
- **Coverage:** Top 10% income/wealth shares, Gini indices (1980-2023)
- **Used For:** Wealth concentration analysis
- **Citation:** Alvaredo, F. et al. (2020). World Inequality Database.

### 4. WHO & IHME (Suicide Data)
- **Files:** `suicide-rate-who-mdb.csv`, GBD datasets
- **Coverage:** 183 countries (1987-2023)
- **Used For:** Mental health trends, age-standardized mortality rates
- **Citation:** World Health Organization (2023); Global Burden of Disease Study 2021.

### 5. Maddison Project Database
- **File:** `gdp-per-capita-maddison-project-database.csv`
- **Coverage:** Historical GDP (1820-2018)
- **Used For:** Long-term economic growth trends
- **Citation:** Bolt, J. & van Zanden, J.L. (2020). Maddison Project Database 2020.

### 6. UN Population & Urbanization
- **Files:** `WUP2025` (Urban), `WPP2022` (Population)
- **Coverage:** 237 countries, 1950-2050 (projections)
- **Used For:** Urbanization rates, population denominators

### 7. OECD Well-being & Social Indicators
- **Files:** Multiple CSVs (Housing, Hours Worked, Family)
- **Coverage:** 38 OECD countries
- **Used For:** Detailed analysis of "High Cost Capitalism" mechanics

---

## 🚀 V. RUNNING GUIDE: HOW TO EXECUTE

### Prerequisites
```bash
cd /home/haseeb/Downloads/WDI_CSV
source .venv/bin/activate
# Required packages: pandas, numpy, matplotlib, seaborn, scikit-learn
```

### 1. Running Global Analysis
```bash
python scripts/GLOBAL_analysis.py
# Outputs: Correlation matrices, global time trends (GDP vs Suicide)
```

### 2. Running Group-wise Analysis
```bash
python scripts/GROUP_WISE_analysis.py
# Outputs: Group profiles (High Cost Cap vs Nordic vs Traditional)
```

### 3. Running Group Comparisons
```bash
python scripts/GROUP_COMPARISON_analysis.py
# Outputs: Statistical tests (MANOVA), effect sizes, distance matrices
```

### 4. Generating Synthesis Report
```bash
python scripts/SYNTHESIS_analysis.py
# Outputs: Consolidated findings and final publication visualizations
```

---

## 🔄 VI. DATA PROCESSING WORKFLOWS

**General processing pipeline applied to all modules:**
1.  **Ingest:** Load raw CSV/Excel files (using chunking for >1GB files).
2.  **Filter:** Select key indicators (reducing from 1000s to <50 vars).
3.  **Clean:** Standardize Country Codes to ISO3, handle missing values (interpolation/imputation).
4.  **Transform:** Convert wide format (years as columns) to long format (Country-Year rows).
5.  **Classify:** Merge with `global_classification_refined.csv` to assign Country Groups.
6.  **Export:** Save as optimized CSVs in `data/processed/`.

**Specific Module Notes:**
*   **WVS:** Reduced 1.38 GB raw data to 48 KB analysis subset for target countries.
*   **WID:** Selectively extracted data for ~30 key countries/regions to avoid processing 600+ empty files.
*   **Suicide:** Marked 2020-2023 data as "INCOMPLETE" due to reporting lags and COVID anomalies.

---

## 💪 VII. PROJECT STRENGTHS & LIMITATIONS

### Strengths
*   **Comprehensive Coverage:** Integrates economic (GDP/GNI), social (WVS), health (Suicide), and institutional (WDI) data over 70 years.
*   **Novel Typology:** Uses a PCA-derived 5-group classification rather than simple "Developed/Developing" binaries.
*   **Data rigor:** All 538 source files tracked, with documented lineage from raw to processed.

### Critical Limitations (See ANALYTICAL_GAPS.md for details)
*   **Time Alignment:** Data exists at different granularities (Annual GDP vs Sporadic WVS Waves).
*   **Suicide Data Gaps:** Country-level time series is sparse for developing nations; global analysis relies on aggregates.
*   **Causality:** Determining directionality (e.g., does inequality cause suicide or vice versa?) is limited by observational data.

---

## 🗺️ VIII. NEXT STEPS ROADMAP

1.  **Execute Global Analysis:** Run `scripts/GLOBAL_analysis.py` to establish baseline correlations.
2.  **Execute Group Analysis:** Run `scripts/GROUP_WISE_analysis.py` to validate the 5-group typology's distinct patterns.
3.  **Synthesis:** Combine findings into the final "Prosperity Paradox" narrative.
4.  **Visualize:** Generate the final 8-10 publication-quality figures (Dual-axis GDP vs Suicide, Group Comparison Heatmaps).

---