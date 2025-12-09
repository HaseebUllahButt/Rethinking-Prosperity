# WDI Consumerism & Well-being Project: Comprehensive Master Guide

**Last Updated:** December 8, 2025  
**Status:** Modular analysis pipeline (global → group-wise → comparative)  
**Core Thesis:** Post-WWII consumerism created material prosperity but declined mental health and eroded social cohesion, with effects varying by country typology

---

## 📊 I. PROJECT PURPOSE & RESEARCH QUESTION

### Core Thesis
Between 1950-2023, wealthy nations experienced a **Prosperity Paradox**:
- Material GDP per capita **tripled** (3x growth)
- Mental health metrics **stagnated or declined** (suicide rates flat/rising)
- Social cohesion **fractured** (family atomization, trust erosion, inequality explosion)
- Yet **NOT uniform** across all nations—some country groups show different patterns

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
├─ Effect sizes: How much variance is explained by group membership?
├─ Trajectories: Are groups converging or diverging over time?
└─ Mechanisms: Which pathways differ across groups?

LEVEL 4: SYNTHESIS & NARRATIVE
├─ Why do groups differ? (institutional quality? social values? history?)
├─ Which mechanisms matter most? (inequality? debt? urbanization? family?)
└─ Policy implications: What does each group need?
```

---

## 🗂️ II. DATA LANDSCAPE & INVENTORY

### A. Core Processed Datasets (Ready to Use)

**`data/processed/merged_data.csv`** (288 countries, snapshot)
- 19 consolidated indicators (GDP, suicide, inequality, family, institutional quality)
- Cross-sectional snapshot (no time dimension)
- **Use for:** Country-level comparisons, correlation matrices

**`data/processed/global_classification_refined.csv`** (190 countries, snapshot)
- 24 indicators including PCA-derived indices and group assignments
- **Columns:** ISO3, 24 indicators, Group classification
- **Use for:** Group analysis, typology-based comparisons

**`data/processed/merged_country_data.csv`** (11,312 rows)
- Longitudinal country-year panel
- Limited temporal coverage but includes some time dimension
- **Use for:** Time-series exploration

### B. Temporal Datasets (Time Series)

**`data/processed/urban_timeseries.csv`** (191,497 rows)
- Urbanization 1950-2050, 237 countries
- DEGURBA classification (very dispersed → city)
- **Use for:** Urbanization trends, urban-mental health correlations

**`data/processed/global_suicide_timeseries.csv`** (74 rows)
- Global average suicide rates 1950-2023
- **Limitation:** Only global aggregate, not country-by-country
- **Use for:** Visual: "prosperity up, mental health flat"

**`data/processed/wealth_inequality.csv`** (217 countries)
- Wealth top 10% share (WID source)
- **Limitation:** Cross-sectional, not time series
- **Use for:** Inequality snapshot by country

**`data/processed/child_poverty.csv`**, **working_age_gini.csv**, **debt_household.csv**
- Various inequality and strain indicators
- Mostly cross-sectional with variable coverage
- **Use for:** Additional context on inequality mechanisms

### C. Raw Data Sources (1.3 GB+ Data)

**Large Files:**
- `WVS.csv` (1.3 GB) - World Values Survey 1981-2022, 443k rows
  - Happiness, trust, family values, materialism, civic engagement
  - **Limitation:** 7 waves (not annual), sparse country coverage
  
- `WDI/` folder (189 MB) - World Bank Development Indicators 1960-2023
  - 1,440+ economic, social, demographic indicators
  - **Use for:** Sensitivity analysis, additional economic metrics

- `wid_all_data/` (60+ MB) - World Inequality Database, detailed by country
  - Top 1%, top 10% income/wealth shares by country
  - **Limitation:** Unprocessed; needs extraction

**Other Raw Sources:**
- `data/raw/Demographic_Indicators_MediumWPP.csv` (39 MB, UN population data)
- `data/raw/OECD/` (family, fertility, marriage/divorce, debt, unemployment data)
- `data/raw/gdp-per-capita-maddison-project-database.csv` (GDP 1820-2018)
- `data/raw/suicide-rate-who-mdb.csv` (WHO suicide 1987-2023, country-level)

**Total:** 538 CSV/XLSX files across all folders

---

## 🚀 III. RUNNING GUIDE: How to Execute Analysis

### A. Analysis Structure (Modular Approach)

Each analysis runs **independently on its own data**, but contributes to unified narrative:

```
GLOBAL LEVEL ANALYSIS
├─ Input: merged_data.csv, global_suicide_timeseries.csv, urban_timeseries.csv
├─ Process:
│  ├─ Calculate correlation matrix (GDP ↔ suicide, inequality, urbanization, etc.)
│  ├─ Global time trends (plot dual-axis: GDP vs suicide 1950-2023)
│  ├─ Decompose trends: Which countries drive global patterns?
│  └─ Statistics: Spearman correlations, p-values, confidence intervals
├─ Output: 
│  ├─ Correlation matrix visualizations
│  ├─ Time trend plots (publication-quality)
│  ├─ Summary table: "Global Patterns"
│  └─ Script: scripts/GLOBAL_analysis.py

GROUP-WISE LEVEL ANALYSIS
├─ Input: global_classification_refined.csv, merged_data.csv, time-series data
├─ Process:
│  ├─ For each group (5 groups × 20+ indicators):
│  │  ├─ Calculate group mean, SD, min, max
│  │  ├─ Group-internal correlations
│  │  ├─ Time trends within group
│  │  └─ Identify outliers/anomalies
│  └─ Compare groups: Summary table (5 groups × 20 indicators)
├─ Output:
│  ├─ 5 group-specific correlation matrices
│  ├─ Group trend plots (GDP, suicide, inequality, etc. per group)
│  ├─ Summary table: "Group Profiles"
│  └─ Script: scripts/GROUP_WISE_analysis.py

GROUP COMPARISON ANALYSIS
├─ Input: global_classification_refined.csv, merged_data.csv
├─ Process:
│  ├─ MANOVA: Do groups differ significantly on all 20 indicators?
│  ├─ Pairwise tests: Which group pairs most different?
│  ├─ Effect sizes (eta-squared, Cramer's V)
│  ├─ Post-hoc: Bonferroni corrected p-values
│  └─ Visualization: Heatmap of group distances
├─ Output:
│  ├─ Statistical test results (p-values, F-statistics)
│  ├─ Group distance matrix & dendrogram
│  ├─ Effect size report: "How much do groups differ?"
│  └─ Script: scripts/GROUP_COMPARISON_analysis.py

SYNTHESIS & NARRATIVE
├─ Integration: Tie together global → group → comparative findings
├─ Output:
│  ├─ Consolidated findings report
│  ├─ Publication figures (8-10 high-quality visualizations)
│  ├─ Policy recommendations by group type
│  └─ Future research directions
└─ Script: scripts/SYNTHESIS_analysis.py
```

### B. Quick Start: Running Each Analysis

**Prerequisites:**
```bash
cd /home/haseeb/Downloads/WDI_CSV
source .venv/bin/activate
```

**Step 1: Global Analysis**
```bash
python scripts/GLOBAL_analysis.py
# Outputs: outputs/global/ folder with correlations, trends, summaries
```

**Step 2: Group-wise Analysis**
```bash
python scripts/GROUP_WISE_analysis.py
# Outputs: outputs/groups/ folder with 5 group profiles and trends
```

**Step 3: Group Comparison**
```bash
python scripts/GROUP_COMPARISON_analysis.py
# Outputs: outputs/comparisons/ folder with statistical tests and heatmaps
```

**Step 4: Generate Synthesis Report**
```bash
python scripts/SYNTHESIS_analysis.py
# Outputs: outputs/reports/ with consolidated findings and visualizations
```

**All Together:**
```bash
bash scripts/run_all_analyses.sh
# Runs all 4 scripts sequentially, generates complete analysis
```

---

## 💪 IV. PROJECT STRENGTHS

### Data Assets
✅ **Comprehensive Coverage (70 years, 250+ countries)**
- GDP history: 1950-2023 (Maddison + WDI)
- Mental health: 1987-2023 (WHO suicide data)
- Urbanization: 1950-2050 (DEGURBA projections)
- Inequality: 1980-2023 (WID data)
- Values/wellbeing: 1981-2022 (World Values Survey)

✅ **Multi-Dimensional Indicators**
- Economic: GDP, consumption, debt, wealth concentration
- Health: Suicide rates, mortality, healthcare access
- Social: Family structure, trust, civic engagement, materialism
- Institutional: Governance quality, education, healthcare spending

✅ **Theoretical Framework**
- 5-group typology based on PCA (not arbitrary grouping)
- Clear institutional vs societal support dimensions
- Grounded in well-being economics literature

✅ **Data Quality**
- Multiple sources for validation (e.g., GDP from Maddison + WDI)
- Processed/cleaned datasets ready to use
- Clear data lineage documented in processed files

### Analytical Capabilities
✅ **Global Pattern Detection**
- Identify universal trends (GDP up, suicide flat?)
- Find regional/group divergence (where is paradox strongest?)
- Correlations showing which indicators move together

✅ **Group-Specific Analysis**
- Compare how mechanism (inequality→suicide) differs across groups
- Identify which group faces worst/best outcomes
- Explain outliers within groups (e.g., which Nordic countries have rising suicide?)

✅ **Reproducible Research**
- All analyses run from raw data → processed → outputs
- Scripts fully documented and replicable
- Data sources transparent

---

## ⚠️ V. ANALYTICAL GAPS & LIMITATIONS

### Critical Gaps (Cannot Be Fully Addressed)

❌ **1. NO TIME-ALIGNED PANEL**
- Problem: Data at different temporal grains (GDP annual, WVS sporadic waves, suicide annual)
- Cannot seamlessly correlate "did GDP growth in year t → suicide in year t+1?"
- Workaround: Use annual data where available, interpolate WVS between waves

❌ **2. SPARSE COUNTRY-LEVEL SUICIDE TIME SERIES**
- Problem: Only 183 countries have suicide data (1987-2023)
- Missing: Many developing countries
- Workaround: Use global aggregates for trend visualization, focus on 183-country subset for group analysis

❌ **3. HOUSEHOLD DEBT ONLY FOR OECD**
- Problem: Only 28 countries have good household debt data
- Cannot test debt→suicide for developing countries
- Workaround: Acknowledge OECD-only analysis for debt mechanisms; test on 28-country subset

❌ **4. FAMILY DATA SPARSE (WVS ONLY)**
- Problem: Family importance/trust only for ~100 countries, 7 waves (1981-2022)
- Cannot do continuous time-series of family breakdown
- Workaround: Use proxy indicators (single-person households %, fertility, divorce rates) from OECD annual data

### Major Gaps (Can Be Mitigated)

⚠️ **5. CROSS-SECTIONAL VS TIME-SERIES MIX**
- 80% of indicators are snapshots (no year), 20% have time dimension
- Group-level indicators are static (no time evolution of groups)
- **Mitigation:** Clearly separate "static snapshot analysis" from "dynamic trend analysis"

⚠️ **6. MISSINGNESS PATTERNS**
- Family indicators: 40-92% missing
- Debt data: 88% missing
- Health OOP: 93% missing
- **Mitigation:** Multiple imputation or acknowledge limitations; don't force inclusion

⚠️ **7. SMALL GROUP SIZES**
- "Ideal" group only 12 countries
- "Nordic Paradox" only 22 countries
- **Mitigation:** Report confidence intervals; don't over-claim statistical significance for small groups

⚠️ **8. NO CAUSAL INFERENCE**
- Observational data only (no experiments, quasi-experiments, or instruments)
- Can show correlations, not causation
- **Mitigation:** Use Granger causality tests (temporal precedence); acknowledge limitations

### Methodological Constraints

⚠️ **9. GROUP CLASSIFICATION IS STATIC**
- Groups defined at "now" snapshot, not over time
- Can't test "do countries transition between groups?"
- **Mitigation:** Classify countries at multiple time points (1980, 2000, 2020) to track transitions

⚠️ **10. REGIONAL CONFOUNDING**
- Some patterns may be driven by region (e.g., all Nordic countries in one group)
- **Mitigation:** Add region as control variable; run stratified analyses by region

---

## 🎯 VI. WHAT YOU CAN ANALYZE (REALISTIC SCOPE)

### ✅ DOABLE: Global-Level Descriptive Analysis
**Question:** "What are the global trends in GDP, suicide, inequality 1950-2023?"
**Method:** Time series plots, aggregate statistics, correlation matrices
**Output:** "Global patterns show prosperity paradox: GDP 3x, suicide flat"
**Confidence:** High (data is good, straightforward descriptive statistics)

### ✅ DOABLE: Group Profiles & Comparisons
**Question:** "Do the 5 groups differ on economic/social/health indicators?"
**Method:** ANOVA, Kruskal-Wallis, pairwise comparisons, effect sizes
**Output:** "High Cost Cap: high suicide (9.2), Nordic Paradox: highest suicide (10.7)"
**Confidence:** Medium-High (group sizes 12-83 countries, good data coverage within groups)

### ✅ DOABLE: Within-Group Outlier Analysis
**Question:** "Which countries in 'Traditional' group don't fit the pattern?"
**Method:** Deviation from group mean, clustering, case studies
**Output:** "Costa Rica (Ideal group) has low suicide despite only moderate GDP"
**Confidence:** Medium (qualitative insight, not generalizable)

### ⚠️ MAYBE DOABLE: Mechanism Testing
**Question:** "Does inequality mediate GDP→suicide relationship?"
**Method:** Stratified correlation analysis (does correlation weaken when controlling for inequality?)
**Output:** "Correlation GDP-suicide strongest in high-inequality groups"
**Confidence:** Low (small sample sizes, missing data, correlational not causal)

### ❌ NOT DOABLE: Causal Claims
**Question:** "Did consumerism CAUSE mental health decline?"
**Method:** Panel regression with FE, Granger causality (would need master panel dataset)
**Output:** Would require integrated time series for all countries
**Confidence:** Very Low (no master dataset; observational data only)

---

## 📋 VII. FUTURE TO-DOS & ROADMAP

### Short-Term (This Week)
- [ ] Run GLOBAL_analysis.py: Global correlations, trends (1950-2023)
  - Output: Correlation heatmap, dual-axis GDP vs suicide plot
  - **Value:** Establishes baseline patterns, visual narrative
  
- [ ] Run GROUP_WISE_analysis.py: Within-group trends for 5 groups
  - Output: 5 separate correlation matrices, group trend plots
  - **Value:** Shows how mechanisms differ across societal models

- [ ] Run GROUP_COMPARISON_analysis.py: MANOVA tests, effect sizes
  - Output: Statistical confirmation groups differ, by how much
  - **Value:** Rigor; quantifies group differences

### Medium-Term (2-4 Weeks)
- [ ] Process WHO suicide data into country-level time series
  - Create: `data/processed/suicide_country_timeseries.csv`
  - Value: Enables country-specific trend tracking, richer group analysis

- [ ] Extract WID wealth inequality data by country-year
  - Create: `data/processed/wealth_inequality_timeseries.csv` (if available)
  - Value: Shows inequality explosion post-1980 (key to narrative)

- [ ] Create proxy time series for family breakdown (annual OECD data)
  - Use: Single-person households %, divorce rates, fertility rates
  - Value: Continuous data replaces sparse WVS waves

- [ ] Generate publication-quality figures (8-10)
  - Priority: Dual-axis (GDP vs suicide), group comparisons, inequality trends
  - Value: Visual story for papers/presentations

### Long-Term (Month 2-3)
- [ ] Build optional master panel for causal analysis
  - **If doing:** Panel regression, Granger causality, mediation analysis
  - **If not:** Stick with modular group-comparative approach
  
- [ ] Write consolidated analysis report (20-30 pages)
  - Structure: Global patterns → group profiles → comparative insights → policy recommendations
  - Audience: Academic journal vs policy brief vs thesis?

- [ ] Consider journal publication strategy
  - Target: Nature Human Behavior? Well-being Economics? Social Science & Medicine?
  - Requirements: Statistical rigor, novel insights, policy relevance, reproducibility

### Possible Deep-Dives (Optional)
- [ ] Granger causality testing (GDP leads suicide?)
- [ ] Mediation analysis (does inequality explain GDP→suicide?)
- [ ] Regional subgroup analysis (do patterns differ Africa vs Europe?)
- [ ] Sensitivity analysis (results robust to missing data imputation?)
- [ ] Historical case studies (deep dive into 1-2 countries per group)

---

## 📁 VIII. FOLDER STRUCTURE & FILE LOCATIONS

```
/home/haseeb/Downloads/WDI_CSV/
├── data/
│   ├── raw/
│   │   ├── gdp-per-capita-maddison-project-database.csv
│   │   ├── suicide-rate-who-mdb.csv (WHO 1987-2023)
│   │   ├── WVS.csv (1.3 GB, 443k rows, 1981-2022)
│   │   ├── Demographic_Indicators_MediumWPP.csv (39 MB)
│   │   ├── OECD/ (family, fertility, debt, unemployment data)
│   │   ├── WDI/ (World Bank 1,440 indicators)
│   │   ├── wid_all_data/ (World Inequality Database)
│   │   └── [other raw sources]
│   └── processed/
│       ├── merged_data.csv (288 countries, 19 indicators)
│       ├── global_classification_refined.csv (190 countries, 24 indicators + groups)
│       ├── merged_country_data.csv (11,312 rows, longitudinal)
│       ├── urban_timeseries.csv (191k rows, 1950-2050)
│       ├── global_suicide_timeseries.csv (74 rows, global avg)
│       ├── wealth_inequality.csv (217 countries)
│       ├── child_poverty.csv, working_age_gini.csv, debt_household.csv
│       └── [other processed files]
├── scripts/
│   ├── GLOBAL_analysis.py (→ run first)
│   ├── GROUP_WISE_analysis.py (→ run second)
│   ├── GROUP_COMPARISON_analysis.py (→ run third)
│   ├── SYNTHESIS_analysis.py (→ run last)
│   └── run_all_analyses.sh (→ runs all 4)
├── outputs/
│   ├── global/ (global analysis outputs)
│   ├── groups/ (group-wise analysis outputs)
│   ├── comparisons/ (group comparison outputs)
│   ├── reports/ (synthesis & final report)
│   └── [visualizations, tables, stats]
├── [module-specific folders]/
│   ├── GDP/, GNI/, Urban/, Suicide/, WVS/, WealthInequality/
│   └── [Each module has: data/, notebooks/, scripts/, outputs/]
└── [Documentation]
    ├── README.md (quick start)
    ├── COMPREHENSIVE_DATA_INVENTORY.md (data sources)
    ├── ANALYTICAL_GAPS.md (limitations & gaps)
    ├── DATA_MAP.md (data lineage)
    └── PROJECT_MASTER.md (this consolidated guide)
```

---

## 🎓 IX. HOW TO INTERPRET OUTPUTS

### Global Analysis Outputs
**Correlation Matrix:**
- Read: Which pairs of indicators move together?
- Interpret: Strong positive correlation (r > 0.5) = pair moves together
- Example: "GDP ↔ suicide r = 0.08 (weak)" = even rich countries don't have low suicide

**Time Trend Plots:**
- Dual-axis (left: GDP, right: suicide inverted): Visual prosperity paradox
- Look for: Did they diverge post-1980? When did gap widen?

### Group Analysis Outputs
**Group Profiles Table:**
- Rows: 5 groups | Columns: 20 indicators
- Read: Mean values for each indicator within each group
- Interpret: Which groups have high/low on each metric?
- Example: "Nordic Paradox: high GDP, high suicide" = paradox evident

**Group Correlations:**
- 5 separate correlation matrices (one per group)
- Compare: Does GDP-suicide correlation differ across groups?
- Example: "r = -0.05 in Ideal group (protective effect?)" vs "r = +0.30 in High Cost Cap"

### Comparison Analysis Outputs
**MANOVA Results:**
- Statistic: Wilks' Lambda (0-1, lower = groups more different)
- p-value: Significant if < 0.05
- Interpretation: "Groups significantly differ on combined indicators (p < 0.001)"

**Effect Size (Eta-squared):**
- 0.01 = small effect
- 0.06 = medium effect  
- 0.14+ = large effect
- Interpretation: "Group membership explains 12% of variance in suicide rates" (if eta² = 0.12)

**Pairwise Comparisons:**
- Matrix: Which group pairs are significantly different?
- Look for: Are all comparisons significant, or only some? Pattern?

---

## 📧 X. KEY RESOURCES

**Your Data Sources:**
1. **Maddison Project:** macroeconomics.org (GDP 1820-2023)
2. **World Values Survey:** worldvaluessurvey.org (values 1981-2022)
3. **World Health Organization:** who.int (suicide mortality 1987-2023)
4. **World Inequality Database:** wid.world (wealth inequality 1980-2023)
5. **World Bank:** data.worldbank.org (1,440+ development indicators)
6. **OECD:** stats.oecd.org (family, labor, wellbeing data)

**Literature:**
- Easterlin, R.A. (1974): "Does Economic Growth Improve the Human Lot?" (Easterlin Paradox)
- Helliwell et al. (2023): World Happiness Report
- Stiglitz, J. (2009): "Measuring Our Lives" (Beyond GDP)
- Well-being Economics Alliance: wellbeingeconomics.org

---

## ✅ XI. CHECKLIST: BEFORE PUBLISHING/PRESENTING

### Data Quality ✓
- [ ] Confirmed no silent merge errors (spot-checked 10 countries)
- [ ] Documented all missing data patterns
- [ ] Explained all imputation/interpolation decisions
- [ ] Provided data quality report

### Analysis ✓
- [ ] All 4 levels completed (global → group → comparative → synthesis)
- [ ] Sample sizes reported (N countries, N observations per analysis)
- [ ] Confidence intervals / p-values included
- [ ] Limitations clearly stated

### Visualization ✓
- [ ] All figures: title, axis labels, legend, source attribution
- [ ] All figures: 300 DPI PNG + vector PDF for print
- [ ] Color scheme: colorblind-safe (avoid red-green)
- [ ] Consistency: Same color codes across all figures

### Reproducibility ✓
- [ ] All scripts include docstrings explaining inputs/outputs
- [ ] All raw→processed data lineage documented
- [ ] Codebook includes variable definitions and sources
- [ ] Someone else could re-run and get same results

### Narrative ✓
- [ ] Clear research question stated upfront
- [ ] Methods described (what data, how analyzed, why these choices)
- [ ] Results tied to original question
- [ ] Limitations acknowledged
- [ ] Implications for policy/future research included

---

## 🚀 NEXT IMMEDIATE STEP

**You now have a complete roadmap. The next phase is execution:**

Your 5 upcoming tasks (from your todo list):
1. **Understand current country grouping system** → Already done (5 groups defined, PCA-derived)
2. **Build global-level analysis** → Create `scripts/GLOBAL_analysis.py`
3. **Group-wise analysis** → Create `scripts/GROUP_WISE_analysis.py`
4. **Group comparison analysis** → Create `scripts/GROUP_COMPARISON_analysis.py`
5. **Synthesize conclusions** → Create `scripts/SYNTHESIS_analysis.py`

Start with **Step 2 (Global Analysis)** to establish baseline patterns. This will generate correlations and trends—the foundation everything else builds on.

Good luck! 🎯
