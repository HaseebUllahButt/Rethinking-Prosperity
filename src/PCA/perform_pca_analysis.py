#!/usr/bin/env python3
"""
Principal Component Analysis (PCA) for Indicator Dimensionality Reduction
===========================================================================
Reduces 1,678 indicators to ~25-30 principal components while preserving
70-80% of variance. Performs PCA separately for each indicator category.

Author: Data Visualization Project
Date: December 2025
"""

import pandas as pd
import numpy as np
import json
import warnings
from pathlib import Path
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
import matplotlib.pyplot as plt
import seaborn as sns

warnings.filterwarnings('ignore')

# Societal buffer countries
SOCIETAL_BUFFER_COUNTRIES = [
    'Bangladesh', 'India', 'Pakistan', 'Sri Lanka',  # South Asia
    'Cambodia', 'Philippines',  # Southeast Asia
    'Angola', 'Botswana', 'Cameroon', 'Ethiopia', 'Ghana', 'Kenya',  # Sub-Saharan Africa
    'Malawi', 'Nigeria', 'Rwanda', 'Senegal', 'Tanzania', 'Uganda', 'Zambia',
    'Bolivia', 'Ecuador', 'El Salvador', 'Guatemala', 'Haiti', 'Honduras',  # Latin America
    'Nicaragua', 'Paraguay', 'Peru', 'Dominican Republic', 'Jamaica',
    'Egypt', 'Indonesia', 'Jordan', 'Morocco', 'Thailand', 'Vietnam'  # Other
]

class IndicatorPCA:
    """Performs PCA on indicator categories."""
    
    def __init__(self, variance_threshold=0.75):
        """
        Initialize PCA analyzer.
        
        Parameters:
        -----------
        variance_threshold : float
            Cumulative variance to preserve (0.70-0.80 recommended)
        """
        self.variance_threshold = variance_threshold
        self.pca_models = {}
        self.scalers = {}
        self.imputers = {}
        self.results = {}
        
    def load_and_prepare_data(self, dataset_path, country_col, year_col, indicator_cols):
        """
        Load dataset and prepare for PCA.
        
        Parameters:
        -----------
        dataset_path : str
            Path to the dataset
        country_col : str
            Column name for countries
        year_col : str
            Column name for years
        indicator_cols : list
            List of indicator column names
            
        Returns:
        --------
        pd.DataFrame : Prepared data matrix (countries × indicators)
        """
        print(f"  Loading: {dataset_path}")
        df = pd.read_csv(dataset_path)
        
        # Filter for societal buffer countries
        df = df[df[country_col].isin(SOCIETAL_BUFFER_COUNTRIES)]
        
        if len(df) == 0:
            print(f"  ⚠️ No societal buffer countries found!")
            return None
        
        # Use most recent year for each country (or average across years)
        if year_col in df.columns:
            # Get most recent year data
            df_recent = df.sort_values(year_col).groupby(country_col).last().reset_index()
        else:
            df_recent = df.copy()
        
        # Extract indicator columns
        if indicator_cols:
            data_matrix = df_recent[indicator_cols]
        else:
            # Exclude metadata columns
            exclude_cols = [country_col, year_col, 'Code', 'ISO3', 'ISO3_code', 'ISO2_code']
            indicator_cols = [col for col in df_recent.columns if col not in exclude_cols]
            data_matrix = df_recent[indicator_cols]
        
        print(f"  Shape: {data_matrix.shape} (countries × indicators)")
        print(f"  Missing values: {data_matrix.isna().sum().sum()} ({data_matrix.isna().mean().mean()*100:.1f}%)")
        
        return data_matrix, df_recent[country_col].values
    
    def check_pca_suitability(self, data_matrix):
        """Check if data is suitable for PCA."""
        # Remove columns with >80% missing values
        missing_pct = data_matrix.isna().mean()
        valid_cols = missing_pct[missing_pct < 0.8].index
        
        if len(valid_cols) < 3:
            print(f"  ⚠️ Only {len(valid_cols)} valid indicators (need ≥3)")
            return None
        
        data_clean = data_matrix[valid_cols].copy()
        
        # Check for zero variance columns
        variance = data_clean.var()
        non_zero_var = variance[variance > 1e-10].index
        data_clean = data_clean[non_zero_var]
        
        print(f"  Valid indicators after filtering: {len(data_clean.columns)}")
        
        if len(data_clean.columns) < 3:
            print(f"  ⚠️ Insufficient indicators for PCA")
            return None
        
        return data_clean
    
    def fit_pca(self, data_matrix, category_name, countries):
        """
        Fit PCA model on data matrix.
        
        Parameters:
        -----------
        data_matrix : pd.DataFrame
            Data matrix (countries × indicators)
        category_name : str
            Name of indicator category
        countries : np.array
            Country names
            
        Returns:
        --------
        dict : PCA results including components, loadings, explained variance
        """
        print(f"\n{'='*70}")
        print(f"PCA: {category_name}")
        print(f"{'='*70}")
        
        # Check suitability
        data_clean = self.check_pca_suitability(data_matrix)
        if data_clean is None:
            return None
        
        # Impute missing values
        imputer = SimpleImputer(strategy='median')
        data_imputed = imputer.fit_transform(data_clean)
        
        # Standardize
        scaler = StandardScaler()
        data_scaled = scaler.fit_transform(data_imputed)
        
        # Determine number of components
        # First, fit with all components to see variance explained
        pca_full = PCA()
        pca_full.fit(data_scaled)
        
        cumsum_variance = np.cumsum(pca_full.explained_variance_ratio_)
        n_components = np.argmax(cumsum_variance >= self.variance_threshold) + 1
        n_components = max(1, min(n_components, len(data_clean.columns)))
        
        print(f"  Indicators: {len(data_clean.columns)}")
        print(f"  Components to preserve {self.variance_threshold*100:.0f}% variance: {n_components}")
        
        # Fit final PCA
        pca = PCA(n_components=n_components)
        components = pca.fit_transform(data_scaled)
        
        # Store models
        self.pca_models[category_name] = pca
        self.scalers[category_name] = scaler
        self.imputers[category_name] = imputer
        
        # Create component dataframe
        component_names = [f"{category_name}_PC{i+1}" for i in range(n_components)]
        df_components = pd.DataFrame(
            components,
            columns=component_names,
            index=countries
        )
        
        # Create loadings dataframe
        loadings = pd.DataFrame(
            pca.components_.T,
            columns=component_names,
            index=data_clean.columns
        )
        
        # Get top contributing indicators for each component
        top_indicators = {}
        for i, col in enumerate(component_names):
            top_5 = loadings[col].abs().nlargest(5)
            top_indicators[col] = {
                'indicators': top_5.index.tolist(),
                'loadings': top_5.values.tolist()
            }
        
        print(f"\n  Explained Variance by Component:")
        for i, var in enumerate(pca.explained_variance_ratio_):
            print(f"    {component_names[i]}: {var*100:.1f}%")
        print(f"  Total Variance Explained: {pca.explained_variance_ratio_.sum()*100:.1f}%")
        
        # Store results
        results = {
            'category': category_name,
            'n_original_indicators': len(data_clean.columns),
            'n_components': n_components,
            'explained_variance_ratio': pca.explained_variance_ratio_.tolist(),
            'cumulative_variance': cumsum_variance[n_components-1],
            'components': df_components,
            'loadings': loadings,
            'top_indicators': top_indicators,
            'indicator_names': data_clean.columns.tolist()
        }
        
        self.results[category_name] = results
        return results
    
    def plot_scree(self, category_name, save_path=None):
        """Plot scree plot for a category."""
        if category_name not in self.pca_models:
            print(f"No PCA model for {category_name}")
            return
        
        pca = self.pca_models[category_name]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
        
        # Scree plot
        ax1.plot(range(1, len(pca.explained_variance_ratio_) + 1),
                pca.explained_variance_ratio_, 'bo-')
        ax1.axhline(y=0.1, color='r', linestyle='--', alpha=0.5)
        ax1.set_xlabel('Principal Component')
        ax1.set_ylabel('Explained Variance Ratio')
        ax1.set_title(f'Scree Plot - {category_name}')
        ax1.grid(True, alpha=0.3)
        
        # Cumulative variance
        cumsum = np.cumsum(pca.explained_variance_ratio_)
        ax2.plot(range(1, len(cumsum) + 1), cumsum, 'ro-')
        ax2.axhline(y=self.variance_threshold, color='g', linestyle='--', alpha=0.5,
                   label=f'{self.variance_threshold*100:.0f}% threshold')
        ax2.set_xlabel('Number of Components')
        ax2.set_ylabel('Cumulative Explained Variance')
        ax2.set_title(f'Cumulative Variance - {category_name}')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"  Saved: {save_path}")
        
        plt.close()
    
    def export_results(self, output_dir):
        """Export PCA results to files."""
        output_dir = Path(output_dir)
        output_dir.mkdir(exist_ok=True)
        
        print(f"\n{'='*70}")
        print("EXPORTING RESULTS")
        print(f"{'='*70}")
        
        # Combine all components into one dataframe
        all_components = []
        for category, result in self.results.items():
            if result:
                all_components.append(result['components'])
        
        if all_components:
            df_all_components = pd.concat(all_components, axis=1)
            df_all_components.index.name = 'Country'
            df_all_components.to_csv(output_dir / 'all_principal_components.csv')
            print(f"✓ All components: all_principal_components.csv")
            print(f"  Shape: {df_all_components.shape}")
        
        # Export individual category results
        for category, result in self.results.items():
            if result is None:
                continue
            
            # Components
            result['components'].to_csv(output_dir / f'{category}_components.csv')
            
            # Loadings
            result['loadings'].to_csv(output_dir / f'{category}_loadings.csv')
            
            # Generate scree plot
            self.plot_scree(category, output_dir / f'{category}_scree_plot.png')
        
        # Summary JSON
        summary = {}
        for category, result in self.results.items():
            if result:
                summary[category] = {
                    'n_original_indicators': int(result['n_original_indicators']),
                    'n_components': int(result['n_components']),
                    'explained_variance': [float(x) for x in result['explained_variance_ratio']],
                    'cumulative_variance': float(result['cumulative_variance']),
                    'top_indicators': {
                        k: {
                            'indicators': v['indicators'],
                            'loadings': [float(x) for x in v['loadings']]
                        } for k, v in result['top_indicators'].items()
                    }
                }
        
        with open(output_dir / 'pca_summary.json', 'w') as f:
            json.dump(summary, f, indent=2)
        print(f"✓ Summary: pca_summary.json")
        
        # Create summary report
        self.create_summary_report(output_dir / 'PCA_REPORT.md')
        print(f"✓ Report: PCA_REPORT.md")
    
    def create_summary_report(self, output_path):
        """Create markdown summary report."""
        report = []
        report.append("# Principal Component Analysis Report\n")
        report.append(f"**Date**: December 7, 2025\n")
        report.append(f"**Variance Threshold**: {self.variance_threshold*100:.0f}%\n")
        report.append(f"**Countries**: {len(SOCIETAL_BUFFER_COUNTRIES)} societal buffer countries\n\n")
        
        report.append("## Summary Statistics\n\n")
        
        total_original = sum(r['n_original_indicators'] for r in self.results.values() if r)
        total_components = sum(r['n_components'] for r in self.results.values() if r)
        reduction_pct = (1 - total_components/total_original) * 100 if total_original > 0 else 0
        
        report.append(f"- **Original Indicators**: {total_original}\n")
        report.append(f"- **Principal Components**: {total_components}\n")
        report.append(f"- **Reduction**: {reduction_pct:.1f}%\n\n")
        
        report.append("## Results by Category\n\n")
        
        for category, result in self.results.items():
            if result is None:
                continue
            
            report.append(f"### {category}\n\n")
            report.append(f"- Original indicators: {result['n_original_indicators']}\n")
            report.append(f"- Principal components: {result['n_components']}\n")
            report.append(f"- Variance explained: {result['cumulative_variance']*100:.1f}%\n\n")
            
            report.append("**Component Variance:**\n\n")
            for i, var in enumerate(result['explained_variance_ratio']):
                pc_name = f"{category}_PC{i+1}"
                report.append(f"- {pc_name}: {var*100:.1f}%\n")
            
            report.append("\n**Top Contributing Indicators per Component:**\n\n")
            for pc_name, info in result['top_indicators'].items():
                report.append(f"**{pc_name}:**\n")
                for indicator, loading in zip(info['indicators'], info['loadings']):
                    report.append(f"  - {indicator}: {loading:.3f}\n")
                report.append("\n")
        
        report.append("\n## Files Generated\n\n")
        report.append("- `all_principal_components.csv` - All component scores for each country\n")
        report.append("- `<category>_components.csv` - Component scores per category\n")
        report.append("- `<category>_loadings.csv` - Indicator loadings per category\n")
        report.append("- `<category>_scree_plot.png` - Variance explained plots\n")
        report.append("- `pca_summary.json` - Machine-readable summary\n")
        
        with open(output_path, 'w') as f:
            f.writelines(report)


def main():
    """Main PCA pipeline."""
    print("="*70)
    print("PRINCIPAL COMPONENT ANALYSIS")
    print("Dimensionality Reduction for Indicator Categories")
    print("="*70)
    
    pca_analyzer = IndicatorPCA(variance_threshold=0.75)
    
    # Load coverage analysis to identify best indicators
    print("\nLoading indicator coverage data...")
    df_coverage = pd.read_csv('../PREP/indicators_with_coverage.csv')
    
    # Filter for medium+ coverage (≥50%)
    df_medium = df_coverage[df_coverage['country_coverage_pct'] >= 50].copy()
    print(f"Indicators with ≥50% coverage: {len(df_medium)}")
    
    # Process WDI indicators (largest dataset)
    print("\n" + "="*70)
    print("PROCESSING WDI INDICATORS")
    print("="*70)
    
    # Check column name (could be 'source' or 'dataset')
    source_col = 'source' if 'source' in df_medium.columns else 'dataset'
    wdi_indicators = df_medium[df_medium[source_col] == 'WDI']
    
    # Load categorized indicators from PREP
    print("\nLoading categorized indicators...")
    categories_data = {
        'ECONOMIC_GROWTH': pd.read_csv('../PREP/economic_growth_indicators.csv'),
        'WELLNESS_HEALTH': pd.read_csv('../PREP/wellness_health_indicators.csv'),
        'WELLNESS_EDUCATION': pd.read_csv('../PREP/wellness_education_indicators.csv'),
        'WELLNESS_SOCIAL': pd.read_csv('../PREP/wellness_social_indicators.csv'),
        'WELLNESS_ENVIRONMENT': pd.read_csv('../PREP/wellness_environment_indicators.csv'),
        'WELLNESS_LIVING_CONDITIONS': pd.read_csv('../PREP/wellness_living_conditions_indicators.csv'),
        'WELLNESS_DEMOGRAPHICS': pd.read_csv('../PREP/wellness_demographics_indicators.csv'),
    }
    
    # Filter each category for WDI indicators with good coverage
    categories = {}
    for cat_name, cat_df in categories_data.items():
        # Merge with coverage data
        cat_with_coverage = cat_df.merge(
            df_medium[['indicator_name', 'country_coverage_pct', source_col]],
            on='indicator_name',
            how='inner'
        )
        # Keep only WDI indicators
        cat_wdi = cat_with_coverage[cat_with_coverage[source_col] == 'WDI']
        categories[cat_name] = cat_wdi
        print(f"  {cat_name}: {len(cat_wdi)} indicators with ≥50% coverage")
    
    # Load WDI data
    print("\nLoading WDI dataset...")
    df_wdi = pd.read_csv('../../societal_buffer_v2/wdi_data.csv')
    
    # Process each category
    for category_name, category_indicators in categories.items():
        if len(category_indicators) < 3:
            print(f"\n⚠️ {category_name}: Only {len(category_indicators)} indicators, skipping PCA")
            continue
        
        # Get indicator names
        indicator_names = category_indicators['indicator_name'].tolist()
        
        # Filter WDI data for these indicators
        df_cat = df_wdi[df_wdi['Indicator_Name'].isin(indicator_names)].copy()
        
        if len(df_cat) == 0:
            print(f"\n⚠️ {category_name}: No data found")
            continue
        
        # Reshape to wide format (countries × indicators)
        # Use most recent non-null value for each country-indicator pair
        id_cols = ['Country_Name', 'Indicator_Name']
        year_cols = [str(y) for y in range(1960, 2025)]
        
        # Get most recent value for each country-indicator
        data_dict = {}
        for country in SOCIETAL_BUFFER_COUNTRIES:
            df_country = df_cat[df_cat['Country_Name'] == country]
            country_data = {}
            
            for indicator in indicator_names:
                df_ind = df_country[df_country['Indicator_Name'] == indicator]
                if len(df_ind) > 0:
                    # Get most recent non-null value
                    values = df_ind[year_cols].values.flatten()
                    values = values[~pd.isna(values)]
                    if len(values) > 0:
                        country_data[indicator] = values[-1]  # Most recent
            
            if country_data:
                data_dict[country] = country_data
        
        # Create dataframe
        df_wide = pd.DataFrame.from_dict(data_dict, orient='index')
        
        if df_wide.shape[0] < 5 or df_wide.shape[1] < 3:
            print(f"\n⚠️ {category_name}: Insufficient data ({df_wide.shape})")
            continue
        
        # Perform PCA
        pca_analyzer.fit_pca(df_wide, category_name, df_wide.index.values)
    
    # Export results
    pca_analyzer.export_results('.')
    
    print("\n" + "="*70)
    print("✅ PCA ANALYSIS COMPLETE")
    print("="*70)
    print("\nNext steps:")
    print("1. Review PCA_REPORT.md for detailed results")
    print("2. Use all_principal_components.csv for analysis")
    print("3. Check scree plots to validate component selection")
    print("4. Interpret component loadings for each category")


if __name__ == '__main__':
    main()
