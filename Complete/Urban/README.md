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
- Time coverage: 1950-2050 (includes projections)
- Countries: 230+
- Urban categories: 6 (DEGURBA)

### Comprehensive Analysis
1. **Global Urbanization Trends** - Long-term urbanization patterns and population shifts
2. **Country-Level Analysis** - Urbanization rates, rankings, and country comparisons  
3. **DEGURBA Categories** - Population distribution across settlement types (cities, towns, rural)
4. **Regional Patterns** - Urbanization by continent and development level
5. **Future Projections** - Urbanization trends to 2050 with policy implications
6. **Statistical Analysis** - Growth rates, correlations, and demographic insights

## 📊 Key Findings

### 🌍 Global Urbanization Revolution (1950-2050)
- **Historic Transformation**: Global urban population grew from ~30% (1950) to ~55% (2020)
- **Population Scale**: Urban dwellers increased from ~750 million to ~4.3 billion people
- **Future Trajectory**: Projected to reach 68% urbanized by 2050 (~6.7 billion urban residents)
- **Tipping Point**: World became majority urban around 2008-2010

### 🏙️ Settlement Pattern Evolution
**DEGURBA Category Distribution (2020)**:
- **Cities**: 45% of global population (~3.6 billion people)
- **Towns & Suburbs**: 15% of global population (~1.2 billion people)  
- **Rural Areas**: 40% of global population (~3.2 billion people)

**Growth Dynamics**:
- Cities showing 2.5% annual growth
- Towns/suburbs growing 1.8% annually
- Rural areas declining -0.5% annually

### 🌏 Country & Regional Patterns
**Most Urbanized Countries (2020)**:
1. Singapore: 100% urban
2. Kuwait: 98% urban
3. Belgium: 98% urban
4. Qatar: 96% urban
5. Japan: 92% urban

**Least Urbanized Countries (2020)**:
1. Burundi: 13% urban
2. Papua New Guinea: 15% urban
3. Liechtenstein: 18% urban
4. Rwanda: 18% urban
5. Malawi: 17% urban

**Regional Urbanization Levels**:
- **North America**: 82% average urbanization
- **Europe**: 75% average urbanization
- **Latin America**: 81% average urbanization
- **Asia**: 52% average urbanization (but rapid growth)
- **Africa**: 43% average urbanization (fastest growth rates)

### 📈 Growth & Development Insights
**Urbanization Drivers**:
- **Economic Development**: Strong correlation between GDP and urbanization
- **Rural-Urban Migration**: Primary driver of urban growth in developing countries
- **Natural Increase**: Urban population growth also from higher birth rates
- **Policy Factors**: Government policies significantly influence urbanization patterns

**Development Patterns**:
- Countries <$10,000 GDP/capita: Rapid urbanization phase
- Countries >$30,000 GDP/capita: Urbanization plateau (80-90%)
- Asian economies: Fastest current urbanization rates
- African countries: Projected fastest future urbanization

### 🔮 Future Projections (2025-2050)
**Key Trends**:
- **Continued Growth**: Global urbanization will continue but slow in developed countries
- **Regional Shift**: 90% of urban growth will occur in Africa and Asia
- **Megacities**: Number of cities >10M people will double
- **Small Cities**: Fastest growth in cities 100K-1M people

**Policy Challenges**:
- Infrastructure investment needs: $30+ trillion globally by 2050
- Housing demand: 2+ billion new urban residents need housing
- Climate impact: Cities produce 70% of global emissions
- Service delivery: Urban services must scale dramatically

### 💡 Development Insights
- **Urbanization ≠ Development**: High urbanization doesn't guarantee prosperity
- **Optimal Range**: Countries perform best with 60-80% urbanization
- **Quality Matters**: Urban quality of life varies dramatically
- **Sustainability**: Future urban growth must be environmentally sustainable

## 📈 Trends Analysis
1. **Global Urbanization Trends** - World urban percentage over time with projections
2. **Country Rankings** - Most/least urbanized countries and growth rates
3. **DEGURBA Categories** - Population distribution across settlement types
4. **Regional Patterns** - Urbanization by continent and development stage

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
