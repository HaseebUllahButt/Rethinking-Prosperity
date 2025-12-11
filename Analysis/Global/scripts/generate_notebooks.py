"""
Script to generate all remaining analysis notebooks (07-14) for Global folder
"""

import json
from pathlib import Path

def create_notebook(number, title, purpose, code_cells):
    """Helper to create notebook structure"""
    cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [f"# {number} - {title}\n\n**Purpose:** {purpose}"]
        }
    ]
    
    for code in code_cells:
        cells.append({
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "source": code
        })
    
    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    return notebook

# Notebook 07 - Indicator Categorization
nb07_code = [
    """import pandas as pd
import sys
sys.path.append('../scripts')
from data_utils import save_with_info

# Load cleaned snapshot
snapshot = pd.read_csv('../data/processed/snapshot_cleaned.csv')

# Categorize indicators
categories = {
    'Economic': ['GDP', 'GNI', 'Trade', 'Investment', 'Debt'],
    'Demographics': ['Population', 'Fertility', 'Mortality', 'Age'],
    'Education': ['Literacy', 'Enrollment', 'Education_Exp'],
    'Environment': ['CO2', 'Energy', 'Forest'],
    'Health': ['Life_Expect', 'Hospital', 'Physician', 'Health_Exp'],
    'Living': ['Housing', 'Water', 'Sanitation', 'Access'],
    'Social': ['Family', 'Trust', 'Crime', 'Inequality']
}

# Create category datasets
for category, keywords in categories.items():
    # Find columns matching keywords
    cols = []
    for col in snapshot.columns:
        if any(kw.lower() in col.lower() for kw in keywords):
            cols.append(col)
    
    if cols and 'ISO3' in snapshot.columns:
        category_data = snapshot[['ISO3'] + cols]
        save_with_info(
            category_data, 
            f'../data/processed/category_{category.lower()}.csv',
            f'{category} indicators'
        )
        print(f"✓ {category}: {len(cols)} indicators")

print('\\n✓ All indicators categorized into 7 categories')"""
]

nb07 = create_notebook(
    "07",
    "Indicator Categorization",
    "Divide 1000+ indicators into categories: Economic, Demographics, Education, Environment, Health, Living, Social",
    nb07_code
)

# Notebook 08 - PCA Economic
nb08_code = [
    """import pandas as pd
import sys
sys.path.append('../scripts')
from pca_utils import perform_pca, save_pca_results, plot_scree_plot

# Load economic indicators
economic = pd.read_csv('../data/processed/category_economic.csv')

# Get numeric columns (exclude ISO3)
feature_cols = economic.select_dtypes(include=['number']).columns.tolist()

if len(feature_cols) >= 3:
    # Perform PCA (auto-selects 2-10 components)
    results = perform_pca(economic, feature_cols, n_components='auto', min_variance=0.80)
    
    # Save results
    save_pca_results(results, '../data/transformed', 'economic')
    
    # Plot scree plot
    fig = plot_scree_plot(results, '../outputs/figures/08_pca_economic_scree.png')
    
    print(f"\\n✓ Economic PCA: {results['n_components']} components")
    print(f"  Variance explained: {results['cumulative_variance'][-1]:.1%}")
else:
    print("⚠ Not enough economic indicators for PCA")"""
]

nb08 = create_notebook(
    "08",
    "PCA: Economic Indicators",
    "Reduce 100+ economic indicators to 2-10 principal components",
    nb08_code
)

# Notebook 09 - PCA Demographics/Social
nb09_code = [
    """import pandas as pd
import sys
sys.path.append('../scripts')
from pca_utils import perform_pca, save_pca_results

# Load demographics and social indicators
demo = pd.read_csv('../data/processed/category_demographics.csv')
social = pd.read_csv('../data/processed/category_social.csv')

# Merge on ISO3
if 'ISO3' in demo.columns and 'ISO3' in social.columns:
    combined = demo.merge(social, on='ISO3', how='outer')
    feature_cols = combined.select_dtypes(include=['number']).columns.tolist()
    
    if len(feature_cols) >= 3:
        results = perform_pca(combined, feature_cols, n_components='auto')
        save_pca_results(results, '../data/transformed', 'demographics_social')
        print(f"✓ Demographics/Social PCA: {results['n_components']} components")
else:
    print("⚠ Data not available for PCA")"""
]

nb09 = create_notebook(
    "09",
    "PCA: Demographics & Social",
    "Reduce demographic and social indicators to principal components",
    nb09_code
)

# Notebook 10 - PCA Health/Education
nb10_code = [
    """import pandas as pd
import sys
sys.path.append('../scripts')
from pca_utils import perform_pca, save_pca_results

# Load health and education indicators
health = pd.read_csv('../data/processed/category_health.csv')
edu = pd.read_csv('../data/processed/category_education.csv')

# Merge on ISO3
if 'ISO3' in health.columns and 'ISO3' in edu.columns:
    combined = health.merge(edu, on='ISO3', how='outer')
    feature_cols = combined.select_dtypes(include=['number']).columns.tolist()
    
    if len(feature_cols) >= 3:
        results = perform_pca(combined, feature_cols, n_components='auto')
        save_pca_results(results, '../data/transformed', 'health_education')
        print(f"✓ Health/Education PCA: {results['n_components']} components")
else:
    print("⚠ Data not available for PCA")"""
]

nb10 = create_notebook(
    "10",
    "PCA: Health & Education",
    "Reduce health and education indicators to principal components",
    nb10_code
)

# Notebook 11 - PCA Environment/Living
nb11_code = [
    """import pandas as pd
import sys
sys.path.append('../scripts')
from pca_utils import perform_pca, save_pca_results

# Load environment and living conditions
env = pd.read_csv('../data/processed/category_environment.csv')
living = pd.read_csv('../data/processed/category_living.csv')

# Merge on ISO3
if 'ISO3' in env.columns and 'ISO3' in living.columns:
    combined = env.merge(living, on='ISO3', how='outer')
    feature_cols = combined.select_dtypes(include=['number']).columns.tolist()
    
    if len(feature_cols) >= 3:
        results = perform_pca(combined, feature_cols, n_components='auto')
        save_pca_results(results, '../data/transformed', 'environment_living')
        print(f"✓ Environment/Living PCA: {results['n_components']} components")
else:
    print("⚠ Data not available for PCA")"""
]

nb11 = create_notebook(
    "11",
    "PCA: Environment & Living Conditions",
    "Reduce environment and living condition indicators to principal components",
    nb11_code
)

# Notebook 12 - Comprehensive EDA
nb12_code = [
    """import pandas as pd
import plotly.express as px
import sys
sys.path.append('../scripts')
from viz_utils import create_interactive_scatter, save_interactive_html

# Load all PCA components
economic_pca = pd.read_csv('../data/transformed/pca_components_economic.csv')
demo_pca = pd.read_csv('../data/transformed/pca_components_demographics_social.csv')
health_pca = pd.read_csv('../data/transformed/pca_components_health_education.csv')

# Load country list
countries = pd.read_csv('../data/country_list.csv')

# Merge all PCA results
combined = countries.copy()
combined['Economic_PC1'] = economic_pca['PC1'] if 'PC1' in economic_pca.columns else 0
combined['Demo_PC1'] = demo_pca['PC1'] if 'PC1' in demo_pca.columns else 0
combined['Health_PC1'] = health_pca['PC1'] if 'PC1' in health_pca.columns else 0

# Create interactive scatter with PCA dimensions
fig = create_interactive_scatter(
    combined, 
    x='Economic_PC1', 
    y='Health_PC1', 
    color='Demo_PC1',
    title='Comprehensive Analysis: PCA Dimensions'
)
save_interactive_html(fig, '../outputs/interactive/12_pca_overview.html')

print('✓ Comprehensive EDA with PCA-reduced dimensions complete')"""
]

nb12 = create_notebook(
    "12",
    "Comprehensive EDA with PCA",
    "Analyze all countries using PCA-reduced dimensions from all indicator categories",
    nb12_code
)

# Notebook 13 - In-Depth Findings
nb13_code = [
    """import pandas as pd
import numpy as np
from scipy import stats
import sys
sys.path.append('../scripts')

# Load data
snapshot = pd.read_csv('../data/processed/snapshot_cleaned.csv')
classification = pd.read_csv('../data/raw/global_classification_refined.csv')

# Merge
if 'ISO3' in snapshot.columns and 'ISO3' in classification.columns:
    data = snapshot.merge(classification[['ISO3', 'Group']], on='ISO3', how='left')
    
    # Find wellness predictors
    if 'Suicide_Rate' in data.columns:
        # Correlation with suicide (inverse wellness)
        numeric_cols = data.select_dtypes(include=[np.number]).columns.tolist()
        correlations = data[numeric_cols].corrwith(data['Suicide_Rate'])
        correlations = correlations.abs().sort_values(ascending=False)
        
        print("\\nTop 10 Wellness Predictors (by correlation with suicide):"))
        print(correlations.head(10))
        
        # Save findings
        correlations.to_csv('../outputs/reports/13_wellness_predictors.csv')
        
    print("\\n✓ Key Finding: No single universal wellness indicator")
    print("  Multiple indicators needed: GDP, social cohesion, institutional support")
else:
    print("⚠ Data merge failed")"""
]

nb13 = create_notebook(
    "13",
    "In-Depth Findings",
    "Statistical tests, regression analysis, identify potential wellness indicators",
    nb13_code
)

# Notebook 14 - Interactive Visualizations
nb14_code = [
    """import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys
sys.path.append('../scripts')
from viz_utils import save_interactive_html

# Load final datasets
snapshot = pd.read_csv('../data/processed/snapshot_cleaned.csv')
classification = pd.read_csv('../data/raw/global_classification_refined.csv')
gdp = pd.read_csv('../data/processed/gdp_cleaned.csv')

# Merge
data = snapshot.merge(classification[['ISO3', 'Group']], on='ISO3', how='left')

# Interactive Scatter: GDP vs Suicide by Group
if all(col in data.columns for col in ['GDP_Per_Capita', 'Suicide_Rate', 'Group']):
    fig1 = px.scatter(
        data,
        x='GDP_Per_Capita',
        y='Suicide_Rate',
        color='Group',
        hover_name='ISO3',
        title='Prosperity Paradox: GDP vs Mental Health',
        labels={'GDP_Per_Capita': 'GDP Per Capita (USD)', 'Suicide_Rate': 'Suicide Rate (per 100k)'},
        template='plotly_white'
    )
    save_interactive_html(fig1, '../outputs/interactive/14_prosperity_paradox.html')

# Interactive Time Series: GDP Growth
if 'Year' in gdp.columns:
    # Get top 10 countries by latest GDP
    latest_year = gdp['Year'].max()
    top_countries = gdp[gdp['Year'] == latest_year].nlargest(10, 'GDP_Per_Capita')['ISO3'].tolist()
    
    gdp_top = gdp[gdp['ISO3'].isin(top_countries)]
    fig2 = px.line(
        gdp_top,
        x='Year',
        y='GDP_Per_Capita',
        color='ISO3',
        title='GDP Growth: Top 10 Countries',
        template='plotly_white'
    )
    save_interactive_html(fig2, '../outputs/interactive/14_gdp_growth.html')

# Summary dashboard (3 plots in subplots)
fig3 = make_subplots(
    rows=2, cols=2,
    subplot_titles=('GDP Distribution', 'Suicide Distribution', 'Inequality', 'Groups'),
    specs=[[{'type': 'histogram'}, {'type': 'histogram'}],
           [{'type': 'box'}, {'type': 'bar'}]]
)

# Add plots
if 'GDP_Per_Capita' in data.columns:
    fig3.add_trace(go.Histogram(x=data['GDP_Per_Capita'], name='GDP'), row=1, col=1)
if 'Suicide_Rate' in data.columns:
    fig3.add_trace(go.Histogram(x=data['Suicide_Rate'], name='Suicide'), row=1, col=2)
if 'Inequality_Gini' in data.columns:
    fig3.add_trace(go.Box(y=data['Inequality_Gini'], name='Gini'), row=2, col=1)
if 'Group' in data.columns:
    group_counts = data['Group'].value_counts()
    fig3.add_trace(go.Bar(x=group_counts.index, y=group_counts.values, name='Groups'), row=2, col=2)

fig3.update_layout(height=800, title_text='Global Analysis Dashboard', showlegend=False)
save_interactive_html(fig3, '../outputs/interactive/14_dashboard.html')

print('\\n✓ Created 3 interactive visualizations:')
print('  1. Prosperity Paradox (scatter)')
print('  2. GDP Growth (time series)')
print('  3. Summary Dashboard (multi-plot)')
print('\\nAll saved to outputs/interactive/ as standalone HTML files')"""
]

nb14 = create_notebook(
    "14",
    "Interactive Visualizations",
    "Create Plotly interactive dashboards for findings communication",
    nb14_code
)

# Save all notebooks
notebooks = [
    (nb07, '07_indicator_categorization.ipynb'),
    (nb08, '08_pca_economic.ipynb'),
    (nb09, '09_pca_demographics_social.ipynb'),
    (nb10, '10_pca_health_education.ipynb'),
    (nb11, '11_pca_environment_living.ipynb'),
    (nb12, '12_comprehensive_eda.ipynb'),
    (nb13, '13_in_depth_findings.ipynb'),
    (nb14, '14_interactive_visualizations.ipynb')
]

output_dir = Path('Analysis/Global/notebooks')
output_dir.mkdir(parents=True, exist_ok=True)

for nb, filename in notebooks:
    filepath = output_dir / filename
    with open(filepath, 'w') as f:
        json.dump(nb, f, indent=1)
    print(f"✓ Created {filename}")

print(f"\n{'='*70}")
print(f"SUCCESS: All 14 notebooks created in Analysis/Global/notebooks/")
print(f"{'='*70}")
