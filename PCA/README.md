# Country Grouping Analysis (PCA Folder)

## Overview
This folder contains the final analysis grouping 101 countries based on **Institutional Support** and **Societal Support**.

## Files

### `grouping_analysis.py`
Main analysis script that:
- Loads WDI (World Development Indicators) and WVS (World Values Survey) data
- Calculates Institutional Support: `(UHC Coverage - Gini Index - Unemployment) / 3`
- Calculates Societal Support: `Mean(Family Importance, Religion Importance)`
- Groups countries into 4 categories
- Manually overrides UK classification
- Generates visualization and CSV export

**To run:**
```bash
cd /home/haseeb/Downloads/WDI_CSV/PCA
/home/haseeb/Downloads/WDI_CSV/.venv/bin/python grouping_analysis.py
```

### `country_groups_final.csv`
Final classification of 101 countries with:
- Country Code & Name
- Group Classification (4 groups)
- Institutional Score & Societal Score
- Component metrics: UHC Coverage, Gini Index, Unemployment Rate, Family Importance, Religion Importance

### `grouping_plot.png`
Scatter plot visualization showing all 101 countries labeled by their country code, with quadrant lines and institutional threshold.

## The 4 Groups

1. **Anglo/Low (Low Inst, Low Soc)** - 40 countries
   - Weak state support, weak traditional networks
   - Examples: USA, GBR (manual override), FRA, ITA, BRA

2. **Nordic/German (High Inst, Low Soc)** - 16 countries
   - Strong state support, weak traditional networks
   - Examples: NOR, FIN, SWE, DEU, CAN, AUS

3. **Developing (Low Inst, High Soc)** - 41 countries
   - Weak state support, strong family/religious networks
   - Examples: PAK, IND, CHN, NGA, ESP, GRC

4. **Ideal (High Inst, High Soc)** - 4 countries
   - Strong state support AND strong traditional networks
   - Examples: POL, KAZ, QAT, THA

## Data Sources
- **WDI**: `../data/raw/WDI/WDICSV.csv`
- **WVS**: `../data/processed/wvs_country_year.csv`

## Methodology Notes
- **Time Weighting**: Exponential (2^(Year-2010)) for WDI data to emphasize recent years
- **WVS Years**: 2000-2023 (expanded to include Nordic countries)
- **Manual Override**: UK reclassified to "Anglo/Low" due to NHS operational stress not captured in metrics
- **Threshold**: Institutional score > 0.5 for "High Institutional Support"
