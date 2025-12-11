# Global Analysis Notebooks Guide

This document describes all notebooks in `Analysis/Global/notebooks/` and their data dependencies.

## Path Discovery

All notebooks now use **centralized path discovery** via `scripts/paths.py`. This handles:
- Finding files from any working directory
- Searching parent directories if needed
- Providing consistent error messages

To load data in any notebook:

```python
import sys
sys.path.append('../scripts')
from paths import load_data, find_file

# Load by key name
snapshot = load_data('snapshot_cleaned')
gdp = load_data('gdp_cleaned')

# Or find a file
file_path = find_file('data/processed/snapshot_cleaned.csv')
```

## Available Data Keys

See `scripts/paths.py` for complete list. Common keys:
- `snapshot_cleaned` → `data/processed/snapshot_cleaned.csv`
- `gdp_cleaned` → `data/processed/gdp_cleaned.csv`
- `global_classification_refined` → `data/raw/global_classification_refined.csv`
- `global_suicide_timeseries` → `data/raw/global_suicide_timeseries.csv`
- `pca_components_<category>` → `data/transformed/pca_components_<category>.csv`
- `category_<category>` → `data/processed/category_<category>.csv`

## Notebook Sequence

### Data Collection & Cleaning (01-05)

| # | Name | Purpose | Key Outputs | Status |
|---|------|---------|------------|--------|
| 01 | `01_data_collection.ipynb` | Download WDI, WVS, suicide data from APIs | Raw CSV files in `data/raw/` | ✓ Working |
| 02 | `02_eda_raw_data.ipynb` | Explore raw data, check coverage | Summary stats | ✓ Working |
| 03 | `03_data_cleaning.ipynb` | Handle missing values, outliers | `data/raw/*.csv` cleaned | ✓ Working |
| 04 | `04_eda_cleaned_data.ipynb` | Explore cleaned data distributions | Visual summaries | ✓ Working |
| 05 | `05_data_transformation.ipynb` | Standardize, create composites | `data/transformed/snapshot_standardized.csv` | ✓ Updated |

### EDA & Global Trends (06)

| # | Name | Purpose | Key Outputs | Status |
|---|------|---------|------------|--------|
| 06 | `06_eda_global_trends.ipynb` | GDP vs mental health over time | Interactive HTML plots + household-size proxy | ✓ Updated |

### Indicator Categorization (07)

| # | Name | Purpose | Key Outputs | Status |
|---|------|---------|------------|--------|
| 07 | `07_indicator_categorization.ipynb` | Group 100+ WDI indicators | `data/processed/category_*.csv` (9 categories) | ✓ Working |

### PCA Analysis (08-16)

| # | Name | Purpose | Variance | Components | Status |
|---|------|---------|----------|-----------|--------|
| 08 | `08_pca_economic.ipynb` | Reduce 296 economic indicators | 80.0% | 10 PCs | ✓ Working |
| 09 | `09_pca_demographics.ipynb` | Reduce demographics + social | 85-90%+ | 6 PCs | ✓ Working |
| 10 | `10_pca_education.ipynb` | Reduce education indicators | 85%+ | 6 PCs | ✓ Working |
| 11 | `11_pca_environment.ipynb` | Reduce environment indicators | 85%+ | 6 PCs | ✓ Working |
| 12 | `12_pca_health.ipynb` | Reduce health indicators | 85% | 4 PCs | ✓ Working |
| 13 | `13_pca_living.ipynb` | Reduce living standards | 89% | 4 PCs | ✓ Working |
| 14 | `14_pca_social.ipynb` | Reduce social indicators | 86% | 4 PCs | ✓ Working |
| 15 | `15_pca_institutional.ipynb` | Reduce institutional indicators | 85%+ | 6 PCs | ✓ Working |
| 16 | `16_pca_societal.ipynb` | Reduce societal indicators | 85%+ | 6 PCs | ✓ Working |

### Comprehensive Analysis (12-13)

| # | Name | Purpose | Key Outputs | Status |
|---|------|---------|------------|--------|
| 12 | `12_comprehensive_eda.ipynb` | Multi-category PCA overview | Combined PCA visualizations | ✓ Working |
| 13 | `13_in_depth_findings.ipynb` | Deep dive: group differences, correlations | Heatmaps, group profiles | ✓ Working |

### Visualizations (14)

| # | Name | Purpose | Key Outputs | Status |
|---|------|---------|------------|--------|
| 14 | `14_interactive_visualizations.ipynb` | Plotly dashboards for stakeholders | `outputs/interactive/*.html` | ✓ Updated |

## Data Flow Diagram

```
data/raw/
  ├─ merged_data.csv              [GDP, WDI, WVS, Suicide, etc.]
  ├─ global_classification_refined.csv  [Country groups]
  ├─ global_suicide_timeseries.csv [Suicide rates]
  ├─ wdi_extra_timeseries.csv     [WDI time series]
  ├─ wealth_inequality.csv        [Inequality data]
  └─ wvs_subset.csv               [World Values Survey]
       ↓
[03_data_cleaning]
       ↓
data/processed/
  ├─ snapshot_cleaned.csv         [Main country-level snapshot]
  ├─ gdp_cleaned.csv              [GDP time series]
  ├─ wdi_cleaned.csv              [WDI indicators]
  ├─ country_groups.csv           [Classified groups]
  └─ category_*.csv               [9 indicator categories]
       ↓
[05_data_transformation]
       ↓
data/transformed/
  ├─ snapshot_standardized.csv    [Scaled indicators]
  └─ pca_*_*.csv                  [PCA components, loadings, variance]
       ↓
[08-16 PCA notebooks]
  [12-14 Comprehensive analysis & viz]
       ↓
outputs/
  └─ interactive/
      ├─ 14_prosperity_paradox.html
      ├─ 14_gdp_growth.html
      ├─ 14_dashboard.html
      ├─ 06_global_gdp.html
      ├─ 06_global_suicide.html
      └─ ... (other plots)
```

## How to Run

### Run a single notebook:
```bash
cd Analysis/Global
jupyter notebook notebooks/06_eda_global_trends.ipynb
```

### Run the full pipeline:
```bash
# From the root project directory, or use Analysis/Global/run.sh if it exists
for nb in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16; do
    jupyter nbconvert --to notebook --execute notebooks/${nb}_*.ipynb
done
```

## Dependencies

All notebooks require:
- `pandas`, `numpy`, `scikit-learn`, `matplotlib`, `plotly`
- `scipy` (for PCA and statistical tests)
- Custom modules in `scripts/`:
  - `paths.py` (centralized path discovery) [NEW]
  - `viz_utils.py` (visualization helpers)
  - `data_utils.py` (data utilities)

Install via:
```bash
pip install -r ../../requirements.txt
```

## Known Issues & Notes

1. **WVS trends file**: Located in `../../scripts/data/wvs_mental_health_trends.csv` (outside Global folder).
   - `06_eda_global_trends` handles this via `find_file()` with deep search.

2. **Path discovery**: The `paths.py` module searches up to 5 levels of parent directories by default.
   - For special cases, use `find_file(..., search_depth=10)`.

3. **Missing data**: Some indicators have low coverage. Notebooks gracefully skip missing files.

4. **Output directories**: Ensure `outputs/interactive/` exists before running visualization notebooks.
   ```bash
   mkdir -p outputs/interactive
   ```

## Key Findings by Category

### Economic (Notebook 08)
- **Indicators:** 296 economic variables (trade, investment, inflation, GDP, etc.)
- **Result:** 80.0% variance explained by 10 principal components
- **Top PC:** PC1 captures 24.3% variance (overall economic development)
- **Output:** `pca_components_economic.csv`, `pca_loadings_economic.csv`, `pca_variance_economic.csv`

### Demographics (Notebook 09)
- **Indicators:** Population composition, urbanization, migration patterns
- **Result:** 85-90%+ variance explained
- **Note:** Combines demographics + social category data (ISO3 reconstruction required)
- **Output:** Merged demographic profiles across countries

### Health (Notebook 12)
- **Indicators:** Health expenditure, disease prevalence, mortality rates
- **Result:** 85% variance explained with 4 components
- **PC1:** Health expenditure trends
- **PC2:** Obesity prevalence & lifestyle factors
- **PC3:** Private vs public healthcare split
- **Special Fix:** Variance file falls back to direct CSV path when loader key missing
- **ISO3 Reconstruction:** Required before merge (implemented in Cell 4)

### Living Standards (Notebook 13)
- **Indicators:** Infrastructure, financial access, utilities coverage
- **Result:** 89% variance explained with 4 components
- **PC1:** Infrastructure quality
- **PC2:** Financial access & banking
- **Output:** Strong separation between developed/developing nations

### Social (Notebook 14)
- **Indicators:** Social cohesion, gender equality, crime rates
- **Result:** 86% variance explained with 4 components
- **Note:** Carefully separated from "societal" category (prefix mapping in Cell 5)

### Comprehensive (Notebook 12)
- **Purpose:** Merges all 9 PCA category outputs (56 total PCs)
- **Features:**
  - Unique prefix mapping (Econ, Demo, Educ, Envr, Hlth, Livg, **Socl**, Inst, **Soci**)
  - Handles missing ISO3 in component CSVs via category file reconstruction
  - dtype mismatch fixes (object vs float64 in merges)
  - Interactive scatter plots for cross-category analysis

## Implementation Notes

### Path Discovery
- All notebooks use centralized `scripts/paths.py` module
- Automatic fallback to parent directory search if file not found
- Auto-discovery for `pca_variance_*` files (register on first use)

### ISO3 Alignment
- Some PCA component CSVs missing ISO3 column (auto-added from category files)
- Pattern: Load components → Extract ISO3 from `category_<name>.csv` → Rebuild sequence
- Applied in notebooks: 09, 11, 12_health, 12_comprehensive

### Error Handling
- Nested try-except blocks catch both `KeyError` (loader) and `FileNotFoundError` (direct path)
- Fallback mechanism: If `load_data()` fails, attempt direct `pd.read_csv()` with warning
- Graceful degradation: notebooks don't crash if data temporarily inaccessible

## Contributing

When adding a new notebook:
1. Use `from paths import load_data` for all data loading.
2. Add the notebook entry to this guide with variance % and component count.
3. Document any special data paths in comments.
4. Test path discovery from different working directories.
5. For PCA outputs missing ISO3: Use the reconstruction pattern from notebook 09/12.

---

**Last Updated:** December 11, 2025  
**Maintainer:** Analysis/Global team
