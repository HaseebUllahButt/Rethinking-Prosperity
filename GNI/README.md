# GNI - Gross National Income Analysis

## Overview
Comparative analysis of Gross National Income (GNI) using two methodologies: Atlas method and Purchasing Power Parity (PPP) adjustment.

## Data Dependencies

### Raw Data (From `../data/raw/GNI/`)
- `GNI.csv`: Gross National Income data (Atlas method and PPP).
- `GNI_Metadata.csv`: Country metadata and income group classifications.

### Processed Data (In `data/`)
- `GNI_cleaned.csv` (if generated): Cleaned GNI dataset ready for analysis.

## Preprocessing Steps

1. **Load Atlas GNI Data**
   - Read Atlas method GNI
   - Parse country and year data

2. **Load PPP GNI Data**
   - Read PPP-adjusted GNI
   - Match years with Atlas data

3. **Merge Datasets**
   - Join on country and year
   - Calculate differences and ratios

4. **Add Income Classifications**
   - Low income (<$1,085)
   - Lower-middle income ($1,086-$4,255)
   - Upper-middle income ($4,256-$13,205)
   - High income (>$13,205)

5. **Calculate Metrics**
   ```python
   PPP_Premium = (GNI_PPP - GNI_Atlas) / GNI_Atlas
   ```

## EDA Methodology

### Quantitative Assessment
- Countries: 200+
- Time range: 1990-2023
- Methods: 2 (Atlas, PPP)

### Trend Analysis
1. **Atlas vs PPP Comparison** - Which countries differ most
2. **Income Classification Transitions** - Countries moving up/down
3. **Regional GNI Patterns** - Average GNI by region
4. **GNI-GDP Relationships** - How GNI differs from GDP
5. **Purchasing Power Analysis** - Where money goes furthest
6. **Temporal Trends** - GNI growth rates by income group

## Key Findings

- **Largest PPP Premium**: India, Indonesia, China (PPP 2-3x Atlas)
  - Money goes further, lower cost of living
- **Negative PPP**: Switzerland, Norway (PPP < Atlas)
  - Very high cost of living
- **Fastest GNI Growth**: China, Vietnam, India
- **Income Classification Shifts**: Many Asian countries moving up
- **Regional Leaders**: North America, Western Europe (high income)

## Qualitative Insights

### 1. Market Power vs. Living Standards
The gap between Atlas (Exchange Rate) and PPP methodology reveals a geopolitical reality:
- **Atlas Method**: Measures *external* power (ability to buy foreign goods/weapons). The US dominates here.
- **PPP Method**: Measures *internal* wellbeing (cost of food/housing). China often surpasses the US here.
This divergence explains why developing nations can feel prosperous internally while struggling to project economic power globally.

### 2. The "Tax Haven" Distortion
Small nations like Ireland, Luxembourg, and Singapore show GNI per capita figures that widely diverge from median household income. This "Headquarters Effect" occurs when multinational corporate profits pass through the national accounts, inflating the mean without necessarily raising the standard of living for the median citizen.

### 3. The Middle-Income Trap
The transition from Lower-Middle ($1k-$4k) to Upper-Middle ($4k-$13k) shows the highest friction. Many nations (Brazil, South Africa) stall here as they lose cheap labor advantages before developing high-tech competitive advantages.

## Outputs

Visualizations in `outputs/`:
- Atlas vs PPP scatter plots
- Income classification maps
- Regional GNI comparisons
- PPP premium rankings

## Usage

```bash
# Run analysis
bash run.sh

# Open notebook
jupyter notebook notebooks/EDA.ipynb
```

## Dependencies
- pandas
- numpy
- matplotlib
- seaborn

## Notes

### Methodology Differences

**Atlas Method**:
- Uses 3-year average exchange rates
- Smooths currency volatility
- Better for cross-country comparisons

**PPP Method**:
- Adjusts for cost of living
- Better for comparing living standards
- Accounts for price differences

---

**Last Updated**: December 7, 2025  
**Coverage**: 1990-2023  
**Countries**: 200+
