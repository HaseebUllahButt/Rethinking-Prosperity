# 📋 PREP Directory - Indicator Identification & Dataset Preparation

## 🎯 Purpose

This directory contains scripts and outputs for **comprehensive indicator identification** across all datasets to support the project hypothesis:

> **Hypothesis**: GDP per capita / Economic growth is NOT a good indicator of human wellness in societal buffer countries.

## 📊 Project Context

### Country Groups
- **Societal Buffer Countries**: 36 low-to-middle income countries across:
  - South Asia (4): Bangladesh, India, Pakistan, Sri Lanka
  - Southeast Asia (2): Cambodia, Philippines
  - Sub-Saharan Africa (13): Angola, Botswana, Cameroon, Ghana, Kenya, etc.
  - Latin America (11): Ecuador, Guatemala, Haiti, Honduras, Nicaragua, etc.
  - Other regions (6)

- **OECD Countries**: 47 high-income countries (NOT overlapping with societal buffer)
  - Used only for comparative context (Institutional Buffer group)

## 🔧 Scripts

### 1. `identify_all_indicators.py`
**Purpose**: Comprehensive identification and categorization of ALL available indicators

**Features**:
- Analyzes 7 datasets: Maddison GDP, Maddison Population, WDI, WHO Suicide, WPP Demographics, WUP Urbanization, OECD Wellbeing
- Categorizes 1,678 total indicators into:
  - **Economic Growth** (591): GDP, GNI, income, trade, investment, employment
  - **Human Wellness** (877):
    - Health (112): Mortality, disease, healthcare access
    - Education (185): Enrollment, literacy, quality
    - Social (44): Community, family, employment equity
    - Safety (26): Security, violence, social protection
    - Environment (89): Air, water, sanitation, climate
    - Living Conditions (73): Housing, infrastructure, utilities
    - Demographics (642): Population structure, age, gender, urban/rural
    - Subjective Wellbeing (12): Life satisfaction, happiness
  - **Uncategorized** (393): Needs manual review

**Outputs**:
- `all_indicators_categorized.csv` - Complete indicator list with categories
- `economic_growth_indicators.csv` - All economic indicators
- `human_wellness_indicators.csv` - All wellness indicators combined
- `wellness_*.csv` - Separate files for each wellness subcategory
- `indicators_summary.json` - Statistical summary

**Usage**:
```bash
source ../../myvenv/bin/activate
python identify_all_indicators.py
```

### 2. `oecd_dataset_analysis.py`
**Purpose**: Document why OECD dataset is correctly excluded from societal_buffer_v2

**Analysis**:
- OECD contains 47 high-income countries
- Societal buffer contains 36 low-to-middle income countries
- **Zero overlap** → Correct exclusion

**Output**:
- `OECD_EXCLUSION_DOCUMENTATION.md` - Detailed reasoning

**Usage**:
```bash
source ../../myvenv/bin/activate
python oecd_dataset_analysis.py
```

## 📁 Output Files

### Indicator CSVs (Generated)
All CSV files contain columns: `indicator_name`, `source_dataset`, `categories`, `subcategories`, `coverage_years`, `coverage_countries`, `data_points`

| File | Count | Description |
|------|-------|-------------|
| `all_indicators_categorized.csv` | 1,678 | Complete list with all categories |
| `economic_growth_indicators.csv` | 591 | GDP, income, trade, investment |
| `human_wellness_indicators.csv` | 877 | All wellness dimensions combined |
| `wellness_health_indicators.csv` | 112 | Mortality, disease, healthcare |
| `wellness_education_indicators.csv` | 185 | Enrollment, literacy, attainment |
| `wellness_social_indicators.csv` | 44 | Community, equity, support |
| `wellness_safety_indicators.csv` | 26 | Security, violence, protection |
| `wellness_environment_indicators.csv` | 89 | Pollution, climate, resources |
| `wellness_living_conditions_indicators.csv` | 73 | Housing, utilities, infrastructure |
| `wellness_demographics_indicators.csv` | 642 | Population structure & dynamics |
| `wellness_subjective_wellbeing_indicators.csv` | 12 | Life satisfaction, happiness |

### Documentation Files
- `OECD_EXCLUSION_DOCUMENTATION.md` - Explains OECD dataset exclusion reasoning
- `README.md` - This file

### Metadata
- `indicators_summary.json` - Statistical summary and category counts

## 🔍 Key Findings

### Dataset Coverage
1. **Maddison GDP**: 1 economic indicator (GDP per capita), 1600-2022, 29 countries
2. **Maddison Population**: 1 demographic indicator, 1800-2100, 36 countries
3. **WDI**: 1,516 indicators (largest dataset), multi-dimensional
4. **WHO Suicide**: 1 health indicator (crude suicide rates)
5. **WPP Demographics**: 61 population indicators, comprehensive demographics
6. **WUP Urbanization**: 28 urban development indicators
7. **OECD Wellbeing**: 71 indicators (reference only, no societal buffer countries)

### Categorization Approach
Uses **keyword matching** with comprehensive keyword lists:
- Economic keywords: `gdp`, `gni`, `income`, `capita`, `trade`, `export`, `investment`, etc.
- Health keywords: `mortality`, `death`, `disease`, `health`, `hospital`, `doctor`, etc.
- Education keywords: `education`, `school`, `literacy`, `enrollment`, `teacher`, etc.
- And 6 more wellness subcategories...

### Important Notes
- **OECD dataset** contains ONLY high-income countries → Correctly excluded from societal_buffer_v2
- **393 uncategorized indicators** may need manual review for optimal categorization
- Some indicators appear in multiple categories (e.g., "female enrollment" in both EDUCATION and DEMOGRAPHICS)

## 🎨 Next Steps for Hypothesis Testing

### 1. Indicator Selection
Review generated CSVs and select:
- 5-10 key economic growth indicators
- 10-20 key wellness indicators (2-3 per subcategory)
- Focus on indicators with good coverage (>80% of societal buffer countries)

### 2. Data Preparation
- Merge selected indicators into unified dataset
- Handle missing data (interpolation vs. exclusion)
- Normalize/standardize for comparison
- Align temporal coverage (identify common years)

### 3. Analysis Strategy
**Decoupling Analysis**:
- Identify countries where GDP ↑ but wellness ↓ (or stagnant)
- Time series comparison: Economic growth trends vs wellness trends
- Calculate correlations: Are they weak/negative?

**Anomaly Detection**:
- Find countries with low GDP but high wellness
- Find countries with high GDP growth but low wellness improvement

**Regional Patterns**:
- Compare within societal buffer subgroups
- Identify regional differences in GDP-wellness relationship

### 4. Visualization Priorities
1. **Time Series Dashboard**: Economic growth vs wellness trends (2000-2022)
2. **Scatter Matrix**: GDP vs each wellness dimension
3. **Correlation Heatmap**: Economic indicators vs wellness indicators
4. **Divergence Plots**: Show where GDP and wellness diverge over time
5. **Country Profiles**: Deep dive into specific decoupling cases
6. **Regional Comparison**: South Asia vs Southeast Asia vs Sub-Saharan Africa vs Latin America

### 5. Statistical Tests
- Correlation analysis (Pearson, Spearman)
- Granger causality tests (does GDP "cause" wellness changes?)
- Regression analysis (GDP as predictor of wellness)
- Cluster analysis (group countries by GDP-wellness patterns)

## 🚀 Usage Workflow

```bash
# 1. Activate virtual environment
source ../../myvenv/bin/activate

# 2. Run indicator identification (if not already done)
python identify_all_indicators.py

# 3. Run OECD analysis (if not already done)
python oecd_dataset_analysis.py

# 4. Review outputs
ls -lh *.csv *.json *.md

# 5. Select indicators for visualization
# (Manually review CSVs, create indicator selection list)

# 6. Create visualization notebooks
# (Use selected indicators for targeted analysis)
```

## 📚 Data Sources

| Dataset | Path | Purpose |
|---------|------|---------|
| Maddison GDP | `../../societal_buffer_v2/maddison_gdp.csv` | Historical GDP per capita |
| Maddison Population | `../../societal_buffer_v2/maddison_population.csv` | Long-term population |
| WDI | `../../societal_buffer_v2/wdi_*.csv` | Multi-dimensional indicators |
| WHO Suicide | `../../societal_buffer_v2/who_suicide_rate.csv` | Mental health proxy |
| WPP Demographics | `../../societal_buffer_v2/wpp_demographics.csv` | Population structure |
| WUP Urbanization | `../../societal_buffer_v2/wup_urbanization.csv` | Urban development |
| OECD Wellbeing | `../../cleaned_datasetsv2/oecd_wellbeing_clean.csv` | Reference only (high-income) |

## ⚠️ Important Decisions

### Why OECD is Excluded
- OECD = 47 high-income countries (Australia, Austria, Belgium, Canada, Denmark, France, Germany, Japan, USA, etc.)
- Societal Buffer = 36 low-to-middle income countries
- **Zero overlap** → OECD data not applicable to societal buffer analysis
- OECD data useful ONLY for comparative context (Institutional Buffer vs Societal Buffer)

### Categorization Limitations
- Keyword-based approach may miss nuanced indicators
- Some indicators appear in multiple categories (intentional)
- 393 indicators remain uncategorized (may need domain expertise)
- Consider manual review for critical indicators

## 🎯 Success Criteria

The indicator identification is successful if:
1. ✅ All 7 datasets analyzed comprehensively
2. ✅ Economic growth indicators clearly identified (591 found)
3. ✅ Human wellness indicators categorized by dimension (877 found)
4. ✅ OECD exclusion properly documented (zero overlap confirmed)
5. ✅ Outputs ready for visualization strategy development

---

## 📞 Contact & Contribution

**Project**: DV-Project (Data Visualization - Societal Buffer Analysis)  
**Repository**: HaseebUllahButt/DV-Project  
**Branch**: dataCleaning  
**Directory**: `/home/salar/DV-Project/src/PREP`

For questions about indicator selection or categorization, review the generated CSVs and `indicators_summary.json`.
