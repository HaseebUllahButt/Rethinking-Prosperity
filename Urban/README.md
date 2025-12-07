# Urban - Global Urbanization Trends

## Overview
Analysis of global urbanization patterns using DEGURBA (Degree of Urbanization) and UN World Urbanization Prospects data to understand urban-rural population shifts and development patterns.

## Data Dependencies

### Raw Data (From `../data/raw/`)
- `Urban/DEBRUGAUrban.csv`: DEGURBA (Degree of Urbanization) classification data.
- `Urban/urbanWUP.csv`: UN World Urbanization Prospects (WUP) dataset.
- `WUP2025_Countries_Indicators.csv`: Country-specific urban indicators projection.

### Processed Data (In `data/`)
- `urban_timeseries.csv`: Detailed DEGURBA time series.
- `urban_national_timeseries.csv`: Aggregated national urbanization trends.

## Preprocessing Steps

1. **Load DEGURBA Data**
   - Parse DEGURBA urban categories
   - Extract population by category

2. **Load UN WUP Data**
   - Read urbanization rates by country
   - Match to DEGURBA classifications

3. **Calculate Urbanization Metrics**
   - Urban population percentage
   - Growth rates by category
   - Regional aggregations

4. **Create Time Series**
   - Years: 1950-2050 (includes projections)
   - Save to `data/urban_timeseries.csv`

## EDA Methodology

### Quantitative Assessment
- Dataset shape: ~500,000 rows (detailed), ~30,000 rows (national)
- Time coverage: 1950-2050
- Countries: 230+
- Urban categories: 6 (DEGURBA)

### Trend Analysis
1. **Global Urbanization Trends** - World urban % over time
2. **DEGURBA Categories** - Population distribution across categories
3. **Regional Patterns** - Urbanization by continent
4. **Country Comparisons** - Most/least urbanized countries
5. **Projection Analysis** - Future urbanization trends to 2050
6. **Urban Growth Rates** - Fastest urbanizing regions

## Key Findings

- Global urban population: ~55% (2020), projected ~68% (2050)
- Fastest urbanization: Sub-Saharan Africa, South Asia
- Most urbanized: Singapore, Hong Kong, Kuwait (>95%)
- Least urbanized: Burundi, Papua New Guinea (<20%)
- Megacity growth concentrated in Asia and Africa

## Qualitative Insights

### 1. The "Definition Gap": UN WUP vs. DEGURBA
There is a consistent and significant discrepancy between UN World Urbanization Prospects (WUP) and DEGURBA data.
- **The Gap**: UN WUP estimates are consistently **15-25% higher** than DEGURBA estimates for global urbanization.
- **The Cause**: UN WUP relies on *national definitions* of "urban," which often include administrative boundaries encompassing large rural areas. DEGURBA uses a standardized *population density grid*, counting only physically dense settlements.
- **Implication**: "Political urbanization" (administrative status) is outpacing "Physical urbanization" (density).

### 2. High-Density vs. Sprawl
DEGURBA allows us to distinguish between:
- **Cities**: High-density clusters (>1,500 inhabitants/km²).
- **Towns & Semi-Dense Areas**: The fastest-growing category in many developing regions.
- **Rural Areas**: Still home to nearly half the world's population by strict density standards, despite UN figures suggesting an urban majority.

### 3. Regional Divergence
- **Asia & Africa**: Show the largest gaps between national claims and physical density, suggesting rapid administrative reclassification or sprawling, low-density growth.
- **Europe & Americas**: High alignment between administrative and physical definitions.

## Outputs

Visualizations saved to `outputs/`:
- Urban trend charts
- Regional comparison maps
- DEGURBA category distributions
- Projection scenarios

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
- geopandas (for mapping)

---

**Last Updated**: December 7, 2025  
**Data Coverage**: 1950-2050  
**Countries**: 230+
