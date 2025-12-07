# GDP Data Analysis

This directory contains comprehensive analysis and exploration of GDP-related datasets from the `societal_buffer_v2` directory.

## Contents

### Jupyter Notebooks

1. **`maddison_gdp_exploration.ipynb`**
   - Exploratory data analysis of the Maddison Project Database GDP per capita data
   - Historical GDP trends from 1950+ for various countries
   - Coverage analysis, distribution analysis, growth rate calculations
   - Visualizations: time series, choropleth maps, distributions, heatmaps
   - Focus on long-run historical GDP per capita trends

2. **`wdi_gdp_indicators_exploration.ipynb`**
   - Comprehensive analysis of World Bank WDI GDP indicators
   - Multiple GDP measures: current US$, constant 2015 US$, PPP, growth rates
   - GDP deflator and inflation analysis
   - Natural resource rents as % of GDP
   - Advanced visualizations with Plotly and Matplotlib
   - Correlation analysis between different GDP measures

3. **`integrated_gdp_analysis.ipynb`**
   - Combined analysis of both Maddison and WDI datasets
   - Direct comparison and validation between data sources
   - Country and temporal coverage overlap analysis
   - Data quality assessment and recommendations
   - Best practices for using each dataset
   - Merged dataset creation for further analysis

### Python Scripts

4. **`gdp_analysis.py`**
   - Comprehensive Python script for automated GDP data analysis
   - Loads and analyzes both Maddison and WDI datasets
   - Generates text reports and visualizations
   - Can be run from command line: `python gdp_analysis.py`
   - Creates output directory with:
     - `gdp_analysis_summary.txt` - Detailed text report
     - `maddison_gdp_trends.png` - GDP trends visualization
     - `data_coverage_heatmap.png` - Coverage heatmap

## Datasets Analyzed

### 1. Maddison GDP (`maddison_gdp.csv`)
- **Source**: Maddison Project Database
- **Content**: Long-run historical GDP per capita data
- **Time Period**: 1950-2023 (varies by country, some back to 1820)
- **Coverage**: ~2,632 records across multiple countries
- **Key Variable**: `GDP_per_capita` (in 2011 PPP dollars)
- **Strength**: Historical depth and consistency

### 2. WDI Data (`wdi_data.csv`)
- **Source**: World Bank World Development Indicators
- **Content**: Multiple GDP indicators and variants
- **Time Period**: 1960-2024
- **Coverage**: ~54,578 total records (all indicators)
- **Key Indicators**:
  - `NY.GDP.MKTP.CD` - GDP (current US$)
  - `NY.GDP.MKTP.KD` - GDP (constant 2015 US$)
  - `NY.GDP.PCAP.CD` - GDP per capita (current US$)
  - `NY.GDP.PCAP.KD` - GDP per capita (constant 2015 US$)
  - `NY.GDP.MKTP.KD.ZG` - GDP growth (annual %)
  - `NY.GDP.PCAP.PP.KD` - GDP per capita, PPP
  - `NY.GDP.DEFL.KD.ZG` - Inflation, GDP deflator
  - Various resource rents indicators
- **Strength**: Comprehensive modern data with multiple measures

## Key Features

### Exploratory Data Analysis
- Data quality assessment (missing values, outliers)
- Temporal and geographical coverage analysis
- Statistical summaries and distributions
- Correlation analysis

### Visualizations
- **Time Series**: GDP trends over time for selected countries
- **Choropleth Maps**: Animated global GDP distribution
- **Distributions**: Histograms and box plots of GDP values
- **Heatmaps**: Data availability by country and year
- **Scatter Plots**: Comparisons between datasets
- **Growth Analysis**: Year-over-year growth rate patterns

### Analysis Types
1. **Descriptive Statistics**: Mean, median, quartiles, outliers
2. **Temporal Trends**: Long-term growth patterns
3. **Cross-Country Comparisons**: Top/bottom performers
4. **Growth Rate Analysis**: YoY changes and extreme events
5. **Regional Analysis**: Trends by region/income group
6. **Data Validation**: Cross-dataset comparison

## Usage

### Running Notebooks
```bash
# Navigate to the GDP directory
cd src/GDP

# Launch Jupyter
jupyter notebook

# Open any of the .ipynb files
```

### Running the Analysis Script
```bash
# From the GDP directory
python gdp_analysis.py

# Check the output directory for results
ls output/
```

## Requirements

### Python Packages
```
pandas
numpy
matplotlib
seaborn
plotly
scipy
jupyter
```

### Installation
```bash
pip install pandas numpy matplotlib seaborn plotly scipy jupyter
```

Or if using the project's virtual environment:
```bash
source ../../myvenv/bin/activate
pip install -r requirements.txt  # if available
```

## Key Findings

### Maddison GDP Dataset
- **Coverage**: 1950-2023, with some countries having data back to earlier periods
- **Countries**: ~40-50 countries with comprehensive data
- **Data Quality**: High quality historical data, minimal missing values
- **Best For**: Long-run historical analysis, economic history research

### WDI GDP Indicators
- **Coverage**: 1960-2024 for most indicators
- **Countries**: 200+ countries and territories
- **Data Quality**: Excellent for recent decades (1990+)
- **Best For**: Recent comprehensive analysis, multiple GDP measures

### Dataset Comparison
- **Correlation**: High correlation (>0.95) in overlapping periods
- **Agreement**: Strong agreement validates both sources
- **Complementary**: Maddison for history, WDI for breadth and recent data
- **Recommendation**: Use both strategically based on analysis needs

## Analysis Outputs

### Generated Files
- `output/gdp_analysis_summary.txt` - Comprehensive text report
- `output/maddison_gdp_trends.png` - Historical GDP trends
- `output/data_coverage_heatmap.png` - Coverage visualization
- `maddison_wdi_comparison.csv` - Merged comparison dataset

## Future Enhancements

Potential extensions to this analysis:
1. Regional grouping analysis with WDI metadata
2. Income level classification analysis
3. Integration with other societal buffer indicators
4. Predictive modeling of GDP trends
5. Economic crisis detection and analysis
6. Convergence/divergence analysis between countries
7. GDP composition analysis (sectors, expenditure components)

## Related Documentation

- See `../../SOCIETAL_BUFFER_IDENTIFICATION.md` for context on societal buffer analysis
- See `../../DATA_CLEANING_DOCUMENTATION.md` for data preparation details
- See `../../project-description.md` for overall project objectives

## Notes

- All GDP values from Maddison are in constant international dollars
- WDI provides multiple GDP variants (current, constant, PPP)
- For societal buffer analysis, constant/real GDP measures are most appropriate
- PPP adjustments are important for cross-country welfare comparisons
- Growth rates should be interpreted in historical and regional context

## Contact

For questions about this analysis or to contribute improvements, please refer to the main project documentation.

---
**Last Updated**: December 2025
**Analysis Version**: 1.0
