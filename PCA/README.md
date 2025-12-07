# CountryClassification - Institutional vs Societal Buffer Analysis

## Overview
Principal Component Analysis (PCA) and clustering to classify countries into groups based on their **Institutional Support Index** (welfare state strength) and **Societal Buffer Index** (family/community support).

## Purpose
Identify country types based on how they support citizens:
- **High Cost Capitalism**: Low institutional, low societal (USA, UK, Canada, Australia)
- **Traditional**: Low institutional, high societal (India, Pakistan, Bangladesh)
- **Paradox**: High institutional, variable societal (Japan, Sweden, Germany, Italy)
- **Ideal**: High institutional, high societal (rare - e.g., Turkey)

## Data Dependencies
### Processed Data (In `data/`)
- `country_classification.csv`: 4-category classification map.
- `global_classification.csv`: Full classification dataset with ISI/SBI scores.
- `merged_data.csv`: Merged input dataset (WDI + OECD + WVS + Manual).
- `developmental_strain.csv`: Calculated strain indices.
- `child_poverty.csv`: Inherited manual data.

### Input Sources (Merged into `merged_data.csv`)
- WDI: Education, health, poverty.
- OECD: Housing, debt.
- WVS: Family values, trust.
- Manual: Child poverty.

## Methodology

### Step 1: Calculate Institutional Support Index (ISI)

Components:
- Education expenditure (% GDP)
- Healthcare expenditure/hospital beds
- Corruption control
- Poverty rate (inverted)
- Gini index (inverted)
- Infant mortality (inverted)
- Housing affordability
- Household debt (inverted)
- Child poverty (inverted)

### Step 2: Calculate Societal Buffer Index (SBI)

Components:
- Family importance score (WVS)
- Family trust (WVS)
- Average household size
- Single-person households (inverted)

### Step 3: PCA & Classification

1. Run PCA on ISI and SBI
2. Apply K-Means clustering (k=4 or k=5)
3. Assign countries to categories
4. Manual adjustments for borderline cases

### Step 4: Validation

- Compare with expected groupings
- Validate using case studies
- Refine thresholds if needed

## EDA Methodology

### Quantitative Assessment
- Countries: ~150 with sufficient data
- Indices: 2 composite (ISI, SBI)
- Categories: 4 main + optional 5th (splits Paradox)
- Time period: 2015-2020 (recent data)

### Trend Analysis
1. **Category Distribution** - How many countries in each
2. **Score Distributions** - ISI and SBI histograms
3. **Quadrant Plot** - ISI vs SBI scatter
4. **Regional Patterns** - Categories by world region
5. **Correlation Analysis** - Which factors matter most
6. **Case Studies** - Deep dives on representative countries

## Key Findings

### 4-Category Classification

**High Cost Capitalism** (Low ISI, Low SBI):
- USA, UK, Canada, Australia, Spain
- Weak welfare state, weak family ties
- High economic precarity

**Traditional** (Low ISI, High SBI):
- India, Pakistan, Bangladesh, many African countries
- Weak state, strong family/community
- Reliance on informal support

**Paradox** (High ISI, Variable SBI):
- Japan, Korea (low SBI despite high ISI)
- Sweden, Germany, Italy (high ISI)
- Strong welfare state, various family structures

**Ideal** (High ISI, High SBI):
- Turkey (rare example)
- Strong state AND strong family support
- Few countries achieve this

- **Ideal** (High ISI, High SBI):
  - Turkey (rare example)
  - Strong state AND strong family support

## Qualitative Insights: The 5-Category Typology

### 1. The "Atomized" Anglosphere (High Cost Cap)
Countries like the **USA, UK, and Canada** fall into the "Low Institutional / Low Societal" quadrant. Here, neither the state nor the extended family effectively cushions the individual, leading to high anxiety, high debt, and the "High Cost" of living.

### 2. The "Demographic Strain" of East Asia
We distinguish a new category: **Developmental Strain** (formerly part of Paradox). Nations like **South Korea and China** have modernized so rapidly that traditional family structures collapsed *before* the welfare state fully matured. The result is the world's lowest fertility rates (0.7-1.0), as raising children becomes impossibly expensive and unsupported.

### 3. Statist Individualism (The Nordic Model)
The "Nordic Paradox" is not a contradiction but a design: The state provides such robust support (High ISI) that individuals *don't need* to rely on family (Low SBI). This "Statist Individualism" allows for high personal autonomy but risks social isolation.

## Outputs

### Data Files
All classification CSVs in `outputs/classifications/`:
- `global_classification.csv` - Full results
- `country_classification.csv` - Category mappings
- `supplementary_5category.csv` - 5-way split

### Visualizations
`outputs/`:
- `country_grouping.png` - Main quadrant plot (ISI vs SBI)
- `category_distribution.png` - Bar chart of categories
- `outputs/supplementary/`:
  - `refined_classification_5cat.png` - 5-category version
  - `fertility_comparison.png` - Fertility by category
  - `fertility_vs_workhours.png` - Work-life balance analysis

## Usage

```bash
# Run full classification pipeline
bash run.sh

# Open notebooks
jupyter notebook notebooks/PCA_Analysis.ipynb
# or
jupyter notebook notebooks/DataPreparation.ipynb
```

## Dependencies
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn (PCA, KMeans)
- pycountry

## Notes

### Manual Overrides
- UK manually classified as "High Cost Capitalism" despite borderline scores
- Some countries require manual adjustment due to data quality

### Future Work
- Incorporate additional variables (social trust, volunteer rates)
- Temporal analysis (how countries move between categories)
- Predictive modeling for emerging economies

---

**Last Updated**: December 7, 2025  
**Countries Classified**: ~150  
**Main Output**: 4-category classification system
