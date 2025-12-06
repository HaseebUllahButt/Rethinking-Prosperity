# Country Welfare Classification Analysis

## Quick Start
```bash
bash RUN.sh
```

## Project Structure
```
WDI_CSV/
├── data/
│   ├── raw/              # Original downloaded data
│   │   ├── WDI/         # World Bank WDI data
│   │   ├── OECD/        # OECD datasets
│   │   ├── WVS/         # World Values Survey
│   │   └── other/       # Suicide, household data
│   ├── processed/        # Cleaned & merged datasets
│   └── manual/          # Manually created data
├── scripts/
│   ├── 01_data_processing/  # Data cleaning & merging
│   ├── 02_analysis/         # PCA classification
│   ├── 03_visualization/    # Generate plots
│   └── 04_utilities/        # Helper scripts
└── outputs/
    ├── classifications/     # Final country groupings (CSV)
    ├── visualizations/      # Plots (PNG)
    └── reports/            # Documentation

```

## Main Outputs

**4-Category Classification** (Primary):
1. **High Cost Capitalism** - USA, UK, Canada, Australia, Spain
2. **Traditional** - India, Pakistan, Bangladesh
3. **Paradox** - Japan, Korea, Sweden, Germany, Italy
4. **Ideal** - Turkey (rare)

**Files:**
- `outputs/classifications/global_classification.csv` - Full data with scores
- `outputs/classifications/country_classification.csv` - Country → Category mapping
- `outputs/visualizations/country_grouping.png` - Main quadrant plot

## Supplementary Outputs

**5-Category Analysis** (Optional - splits Paradox):
- `outputs/classifications/supplementary_5category.csv`
- `outputs/visualizations/supplementary/` - Additional plots

## Methodology

**Institutional Support Index** (composite of):
- Education expenditure, Healthcare beds, Corruption control
- Poverty rate, Gini index, Infant mortality
- Housing affordability, Household debt, Child poverty

**Societal Buffer Index** (composite of):
- Family importance, Family trust
- Average household size, Single-person households

**Classification**: Countries grouped by median/percentile thresholds on both indices

## Data Sources
- World Bank WDI
- OECD (housing, debt, work hours)
- World Values Survey
- WHO Suicide Database  
- World Inequality Database

## Requirements
```bash
python 3.8+
pandas, numpy, matplotlib, seaborn, scikit-learn, pycountry
```

## Manual Overrides
- **UK**: Manually classified as "High Cost Capitalism" despite borderline score (see methodology documentation)

## Contact
For questions about methodology or data sources, see `outputs/reports/methodology.md`
