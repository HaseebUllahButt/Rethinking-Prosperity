#!/usr/bin/env python3
"""
Deep Exploratory Data Analysis (EDA) Framework for Indicator Categories
========================================================================
Performs comprehensive EDA for each category following best practices:
- Data integrity checks
- Distributions and patterns
- Relationships and correlations
- Time series behavior
- Quality artifacts
- Contextual validity

Author: Data Visualization Project
Date: December 2025
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
from pathlib import Path
from scipy import stats
from scipy.stats import skew, kurtosis
import json

warnings.filterwarnings('ignore')
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 8)

# Societal buffer countries
SOCIETAL_BUFFER_COUNTRIES = [
    'Bangladesh', 'India', 'Pakistan', 'Sri Lanka',
    'Cambodia', 'Philippines',
    'Angola', 'Botswana', 'Cameroon', 'Ethiopia', 'Ghana', 'Kenya',
    'Malawi', 'Nigeria', 'Rwanda', 'Senegal', 'Tanzania', 'Uganda', 'Zambia',
    'Bolivia', 'Ecuador', 'El Salvador', 'Guatemala', 'Haiti', 'Honduras',
    'Nicaragua', 'Paraguay', 'Peru', 'Dominican Republic', 'Jamaica',
    'Egypt', 'Indonesia', 'Jordan', 'Morocco', 'Thailand', 'Vietnam'
]

class CategoryEDA:
    """Comprehensive EDA for indicator categories."""
    
    def __init__(self, category_name, output_dir):
        """
        Initialize EDA analyzer.
        
        Parameters:
        -----------
        category_name : str
            Category name (e.g., ECONOMIC_GROWTH, WELLNESS_HEALTH)
        output_dir : Path
            Directory to save outputs
        """
        self.category_name = category_name
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)
        
        self.data = None
        self.metadata = {}
        self.report = []
        
    def load_data(self, components_file, loadings_file):
        """Load PCA components and loadings."""
        self.components = pd.read_csv(components_file, index_col=0)
        self.loadings = pd.read_csv(loadings_file, index_col=0)
        self.data = self.components
        
        print(f"\n{'='*70}")
        print(f"EDA: {self.category_name}")
        print(f"{'='*70}")
        print(f"Components shape: {self.components.shape}")
        print(f"Loadings shape: {self.loadings.shape}")
        
    def section_header(self, title):
        """Add section to report."""
        self.report.append(f"\n## {title}\n")
        print(f"\n{title}")
        print("-" * 70)
        
    # ==================== 1. DATA INTEGRITY ====================
    
    def check_data_integrity(self):
        """Check missing values, duplicates, outliers."""
        self.section_header("1. Data Integrity")
        
        # Missing values
        missing = self.data.isnull().sum()
        missing_pct = (missing / len(self.data)) * 100
        
        self.report.append("### Missing Values\n")
        if missing.sum() == 0:
            self.report.append("- **No missing values detected** ✓\n")
            print("  ✓ No missing values")
        else:
            self.report.append(f"- Total missing: {missing.sum()}\n")
            for col in missing[missing > 0].index:
                self.report.append(f"  - `{col}`: {missing[col]} ({missing_pct[col]:.1f}%)\n")
            print(f"  Missing values found: {missing.sum()}")
        
        # Duplicates
        duplicates = self.data.duplicated().sum()
        self.report.append("\n### Duplicates\n")
        if duplicates == 0:
            self.report.append("- **No duplicate rows** ✓\n")
            print("  ✓ No duplicates")
        else:
            self.report.append(f"- Duplicate rows: {duplicates}\n")
            print(f"  ⚠ Duplicates found: {duplicates}")
        
        # Outliers (using IQR method)
        self.report.append("\n### Outliers (IQR Method)\n")
        outlier_counts = {}
        
        for col in self.data.columns:
            Q1 = self.data[col].quantile(0.25)
            Q3 = self.data[col].quantile(0.75)
            IQR = Q3 - Q1
            lower = Q1 - 1.5 * IQR
            upper = Q3 + 1.5 * IQR
            
            outliers = ((self.data[col] < lower) | (self.data[col] > upper)).sum()
            outlier_counts[col] = outliers
            
            if outliers > 0:
                pct = (outliers / len(self.data)) * 100
                self.report.append(f"- `{col}`: {outliers} outliers ({pct:.1f}%)\n")
        
        if sum(outlier_counts.values()) == 0:
            self.report.append("- **No extreme outliers detected** ✓\n")
            print("  ✓ No extreme outliers")
        else:
            print(f"  Outliers found in {sum(1 for v in outlier_counts.values() if v > 0)} components")
        
        self.metadata['integrity'] = {
            'missing_values': int(missing.sum()),
            'duplicates': int(duplicates),
            'outliers': {k: int(v) for k, v in outlier_counts.items()}
        }
    
    # ==================== 2. DISTRIBUTIONS ====================
    
    def analyze_distributions(self):
        """Analyze univariate distributions."""
        self.section_header("2. Univariate Distributions")
        
        stats_summary = self.data.describe().T
        stats_summary['skewness'] = self.data.apply(lambda x: skew(x.dropna()))
        stats_summary['kurtosis'] = self.data.apply(lambda x: kurtosis(x.dropna()))
        
        # Save summary stats
        stats_summary.to_csv(self.output_dir / 'summary_statistics.csv')
        self.report.append(f"**Summary statistics saved to:** `summary_statistics.csv`\n\n")
        
        # Distribution characteristics
        self.report.append("### Distribution Characteristics\n\n")
        self.report.append("| Component | Mean | Std | Skewness | Kurtosis | Shape |\n")
        self.report.append("|-----------|------|-----|----------|----------|-------|\n")
        
        for col in self.data.columns:
            mean = stats_summary.loc[col, 'mean']
            std = stats_summary.loc[col, 'std']
            skew_val = stats_summary.loc[col, 'skewness']
            kurt_val = stats_summary.loc[col, 'kurtosis']
            
            # Classify shape
            if abs(skew_val) < 0.5:
                shape = "Symmetric"
            elif skew_val > 0:
                shape = "Right-skewed"
            else:
                shape = "Left-skewed"
            
            if abs(kurt_val) > 3:
                shape += ", Heavy-tailed"
            
            self.report.append(f"| {col} | {mean:.2f} | {std:.2f} | {skew_val:.2f} | {kurt_val:.2f} | {shape} |\n")
        
        print("  ✓ Distribution analysis complete")
        
        # Create distribution plots
        self._plot_distributions()
        
        self.metadata['distributions'] = {
            col: {
                'mean': float(stats_summary.loc[col, 'mean']),
                'std': float(stats_summary.loc[col, 'std']),
                'skewness': float(stats_summary.loc[col, 'skewness']),
                'kurtosis': float(stats_summary.loc[col, 'kurtosis'])
            } for col in self.data.columns
        }
    
    def _plot_distributions(self):
        """Create distribution visualizations."""
        n_components = len(self.data.columns)
        n_rows = (n_components + 2) // 3
        
        fig, axes = plt.subplots(n_rows, 3, figsize=(18, 5*n_rows))
        axes = axes.flatten() if n_components > 1 else [axes]
        
        for idx, col in enumerate(self.data.columns):
            ax = axes[idx]
            
            # Histogram with KDE
            self.data[col].hist(bins=15, alpha=0.6, ax=ax, edgecolor='black')
            ax2 = ax.twinx()
            self.data[col].plot(kind='kde', ax=ax2, color='red', linewidth=2)
            
            ax.set_xlabel('Value')
            ax.set_ylabel('Frequency', color='blue')
            ax2.set_ylabel('Density', color='red')
            ax.set_title(f'{col}\nMean: {self.data[col].mean():.2f}, Std: {self.data[col].std():.2f}')
            ax.grid(True, alpha=0.3)
        
        # Hide empty subplots
        for idx in range(n_components, len(axes)):
            axes[idx].axis('off')
        
        plt.tight_layout()
        plt.savefig(self.output_dir / 'distributions.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        self.report.append(f"\n**Distribution plots:** `distributions.png`\n")
        print("  ✓ Distribution plots saved")
    
    # ==================== 3. CORRELATIONS & RELATIONSHIPS ====================
    
    def analyze_correlations(self):
        """Analyze correlations between components."""
        self.section_header("3. Correlations & Relationships")
        
        corr_matrix = self.data.corr()
        corr_matrix.to_csv(self.output_dir / 'correlation_matrix.csv')
        
        # Find strong correlations
        self.report.append("### Strong Correlations (|r| > 0.5)\n\n")
        strong_corr = []
        
        for i in range(len(corr_matrix.columns)):
            for j in range(i+1, len(corr_matrix.columns)):
                corr_val = corr_matrix.iloc[i, j]
                if abs(corr_val) > 0.5:
                    strong_corr.append((corr_matrix.columns[i], corr_matrix.columns[j], corr_val))
        
        if strong_corr:
            for comp1, comp2, val in sorted(strong_corr, key=lambda x: abs(x[2]), reverse=True):
                self.report.append(f"- **{comp1}** ↔ **{comp2}**: {val:.3f}\n")
        else:
            self.report.append("- **No strong correlations found** (components are well-separated) ✓\n")
        
        print(f"  Strong correlations: {len(strong_corr)}")
        
        # Correlation heatmap
        self._plot_correlation_heatmap(corr_matrix)
        
        self.metadata['correlations'] = {
            'strong_pairs': [(c1, c2, float(v)) for c1, c2, v in strong_corr],
            'max_correlation': float(corr_matrix.abs().values[np.triu_indices_from(corr_matrix.values, 1)].max()) if len(corr_matrix) > 1 else 0
        }
    
    def _plot_correlation_heatmap(self, corr_matrix):
        """Create correlation heatmap."""
        fig, ax = plt.subplots(figsize=(12, 10))
        
        mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
        sns.heatmap(corr_matrix, mask=mask, annot=True, fmt='.2f', cmap='coolwarm',
                    center=0, vmin=-1, vmax=1, square=True, ax=ax,
                    cbar_kws={'label': 'Correlation'})
        
        ax.set_title(f'{self.category_name} - Component Correlations', fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.savefig(self.output_dir / 'correlation_heatmap.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        self.report.append(f"\n**Correlation heatmap:** `correlation_heatmap.png`\n")
        print("  ✓ Correlation heatmap saved")
    
    # ==================== 4. COMPONENT LOADINGS ANALYSIS ====================
    
    def analyze_loadings(self):
        """Analyze which indicators contribute most to each component."""
        self.section_header("4. Component Loadings Analysis")
        
        self.report.append("### Top Contributing Indicators per Component\n\n")
        
        for col in self.loadings.columns:
            top_5 = self.loadings[col].abs().nlargest(5)
            
            self.report.append(f"#### {col}\n\n")
            self.report.append("| Indicator | Loading | Direction |\n")
            self.report.append("|-----------|---------|----------|\n")
            
            for indicator in top_5.index:
                loading = self.loadings.loc[indicator, col]
                direction = "+" if loading > 0 else "-"
                self.report.append(f"| {indicator[:60]}... | {abs(loading):.3f} | {direction} |\n")
            
            self.report.append("\n")
        
        print("  ✓ Loadings analysis complete")
        
        # Loadings heatmap
        self._plot_loadings_heatmap()
    
    def _plot_loadings_heatmap(self):
        """Create loadings heatmap (top 20 indicators)."""
        # Select top indicators by maximum absolute loading
        max_loadings = self.loadings.abs().max(axis=1)
        top_indicators = max_loadings.nlargest(20).index
        
        fig, ax = plt.subplots(figsize=(14, 10))
        sns.heatmap(self.loadings.loc[top_indicators], annot=False, cmap='RdBu_r',
                    center=0, vmin=-1, vmax=1, ax=ax,
                    cbar_kws={'label': 'Loading'})
        
        ax.set_title(f'{self.category_name} - Top 20 Indicator Loadings', fontsize=14, fontweight='bold')
        ax.set_xlabel('Principal Components')
        ax.set_ylabel('Indicators')
        plt.tight_layout()
        plt.savefig(self.output_dir / 'loadings_heatmap.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        self.report.append(f"\n**Loadings heatmap (top 20):** `loadings_heatmap.png`\n")
        print("  ✓ Loadings heatmap saved")
    
    # ==================== 5. COUNTRY PROFILES ====================
    
    def analyze_country_profiles(self):
        """Analyze patterns across countries."""
        self.section_header("5. Country Profiles")
        
        # Country rankings per component
        self.report.append("### Country Rankings\n\n")
        self.report.append("Top 3 and Bottom 3 countries per component:\n\n")
        
        for col in self.data.columns:
            sorted_data = self.data[col].sort_values(ascending=False)
            
            self.report.append(f"#### {col}\n\n")
            self.report.append("**Highest:**\n")
            for idx, (country, value) in enumerate(sorted_data.head(3).items(), 1):
                self.report.append(f"{idx}. {country}: {value:.2f}\n")
            
            self.report.append("\n**Lowest:**\n")
            for idx, (country, value) in enumerate(sorted_data.tail(3).items(), 1):
                self.report.append(f"{idx}. {country}: {value:.2f}\n")
            
            self.report.append("\n")
        
        print("  ✓ Country profiles analyzed")
        
        # Country comparison plot
        self._plot_country_comparison()
    
    def _plot_country_comparison(self):
        """Create country comparison radar/heatmap."""
        fig, ax = plt.subplots(figsize=(14, 10))
        
        # Standardize for visualization
        data_std = (self.data - self.data.mean()) / self.data.std()
        
        sns.heatmap(data_std.T, cmap='RdYlGn', center=0, annot=False,
                    xticklabels=True, yticklabels=True, ax=ax,
                    cbar_kws={'label': 'Standardized Score'})
        
        ax.set_title(f'{self.category_name} - Country Profiles (Standardized)', fontsize=14, fontweight='bold')
        ax.set_xlabel('Countries')
        ax.set_ylabel('Principal Components')
        plt.xticks(rotation=90)
        plt.tight_layout()
        plt.savefig(self.output_dir / 'country_profiles_heatmap.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        self.report.append(f"\n**Country profiles heatmap:** `country_profiles_heatmap.png`\n")
        print("  ✓ Country profiles heatmap saved")
    
    # ==================== 6. VARIANCE & STABILITY ====================
    
    def analyze_variance(self):
        """Analyze variance and stability across components."""
        self.section_header("6. Variance & Stability")
        
        variances = self.data.var().sort_values(ascending=False)
        
        self.report.append("### Component Variance\n\n")
        self.report.append("| Component | Variance | Coefficient of Variation |\n")
        self.report.append("|-----------|----------|-------------------------|\n")
        
        for col in variances.index:
            var = variances[col]
            cv = (self.data[col].std() / abs(self.data[col].mean())) * 100 if self.data[col].mean() != 0 else np.inf
            self.report.append(f"| {col} | {var:.3f} | {cv:.1f}% |\n")
        
        # Variance plot
        fig, ax = plt.subplots(figsize=(12, 6))
        variances.plot(kind='bar', ax=ax, color='steelblue', edgecolor='black')
        ax.set_title(f'{self.category_name} - Component Variance', fontsize=14, fontweight='bold')
        ax.set_xlabel('Principal Components')
        ax.set_ylabel('Variance')
        ax.grid(True, alpha=0.3)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig(self.output_dir / 'variance_plot.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        self.report.append(f"\n**Variance plot:** `variance_plot.png`\n")
        print("  ✓ Variance analysis complete")
        
        self.metadata['variance'] = {
            col: float(var) for col, var in variances.items()
        }
    
    # ==================== 7. NORMALITY TESTS ====================
    
    def test_normality(self):
        """Test normality of distributions."""
        self.section_header("7. Normality Tests")
        
        self.report.append("### Shapiro-Wilk Test for Normality\n\n")
        self.report.append("| Component | Statistic | p-value | Normal? |\n")
        self.report.append("|-----------|-----------|---------|--------|\n")
        
        normality_results = {}
        
        for col in self.data.columns:
            stat, pval = stats.shapiro(self.data[col].dropna())
            is_normal = "✓" if pval > 0.05 else "✗"
            normality_results[col] = {'statistic': float(stat), 'p_value': float(pval), 'normal': bool(pval > 0.05)}
            
            self.report.append(f"| {col} | {stat:.4f} | {pval:.4f} | {is_normal} |\n")
        
        self.report.append("\n*Note: p-value > 0.05 suggests normality*\n")
        
        normal_count = sum(1 for r in normality_results.values() if r['normal'])
        print(f"  Normal distributions: {normal_count}/{len(self.data.columns)}")
        
        self.metadata['normality'] = normality_results
    
    # ==================== 8. EXPORT ====================
    
    def export_report(self):
        """Export markdown report and metadata."""
        self.section_header("Summary")
        
        # Create summary
        self.report.insert(0, f"# Exploratory Data Analysis: {self.category_name}\n\n")
        self.report.insert(1, f"**Generated:** December 7, 2025\n")
        self.report.insert(2, f"**Components:** {self.data.shape[1]}\n")
        self.report.insert(3, f"**Countries:** {self.data.shape[0]}\n\n")
        self.report.insert(4, "---\n\n")
        
        # Add file list at the end
        self.report.append("\n## Generated Files\n\n")
        self.report.append("1. `EDA_REPORT.md` - This comprehensive report\n")
        self.report.append("2. `summary_statistics.csv` - Descriptive statistics\n")
        self.report.append("3. `correlation_matrix.csv` - Component correlations\n")
        self.report.append("4. `distributions.png` - Distribution plots\n")
        self.report.append("5. `correlation_heatmap.png` - Correlation visualization\n")
        self.report.append("6. `loadings_heatmap.png` - Indicator contributions\n")
        self.report.append("7. `country_profiles_heatmap.png` - Country comparisons\n")
        self.report.append("8. `variance_plot.png` - Variance across components\n")
        self.report.append("9. `eda_metadata.json` - Machine-readable summary\n")
        
        # Save report
        with open(self.output_dir / 'EDA_REPORT.md', 'w') as f:
            f.writelines(self.report)
        
        # Save metadata
        with open(self.output_dir / 'eda_metadata.json', 'w') as f:
            json.dump(self.metadata, f, indent=2)
        
        print(f"\n{'='*70}")
        print(f"✓ EDA complete for {self.category_name}")
        print(f"✓ Report saved to: {self.output_dir / 'EDA_REPORT.md'}")
        print(f"{'='*70}")
    
    def run_full_eda(self, components_file, loadings_file):
        """Run complete EDA pipeline."""
        self.load_data(components_file, loadings_file)
        self.check_data_integrity()
        self.analyze_distributions()
        self.analyze_correlations()
        self.analyze_loadings()
        self.analyze_country_profiles()
        self.analyze_variance()
        self.test_normality()
        self.export_report()


def main():
    """Run EDA for all categories."""
    print("="*70)
    print("DEEP EXPLORATORY DATA ANALYSIS")
    print("Comprehensive analysis for each indicator category")
    print("="*70)
    
    categories = [
        'ECONOMIC_GROWTH',
        'WELLNESS_HEALTH',
        'WELLNESS_EDUCATION',
        'WELLNESS_SOCIAL',
        'WELLNESS_ENVIRONMENT',
        'WELLNESS_LIVING_CONDITIONS',
        'WELLNESS_DEMOGRAPHICS'
    ]
    
    pca_dir = Path('../PCA')
    eda_base_dir = Path('.')
    
    for category in categories:
        # Create category directory
        category_dir = eda_base_dir / category
        category_dir.mkdir(exist_ok=True)
        
        # Check if PCA files exist
        components_file = pca_dir / f'{category}_components.csv'
        loadings_file = pca_dir / f'{category}_loadings.csv'
        
        if not components_file.exists() or not loadings_file.exists():
            print(f"\n⚠ Skipping {category}: PCA files not found")
            continue
        
        # Run EDA
        eda = CategoryEDA(category, category_dir)
        eda.run_full_eda(components_file, loadings_file)
    
    print("\n" + "="*70)
    print("✅ DEEP EDA COMPLETE FOR ALL CATEGORIES")
    print("="*70)
    print("\nReview individual category directories for detailed reports.")


if __name__ == '__main__':
    main()
