"""
Comprehensive PCA Analysis for All 9 Indicator Categories
Reduces 744 indicators to ~40-50 principal components
"""

import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Setup paths
DATA_DIR = Path('Analysis/Global/data/processed')
OUTPUT_DIR = Path('Analysis/Global/data/transformed')
FIG_DIR = Path('Analysis/Global/outputs/figures')

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)

def perform_category_pca(category_name, min_variance=0.80, max_components=10):
    """Perform PCA on a category of indicators"""
    print(f"\n{'='*70}")
    print(f"PCA Analysis: {category_name.upper()}")
    print(f"{'='*70}")
    
    # Load data
    filepath = DATA_DIR / f'category_{category_name}.csv'
    df = pd.read_csv(filepath)
    
    # Separate ISO3 and features
    iso3 = df['ISO3'].values if 'ISO3' in df.columns else None
    feature_cols = [c for c in df.columns if c != 'ISO3']
    X = df[feature_cols].values
    
    print(f"Data shape: {X.shape[0]} countries × {X.shape[1]} indicators")
    
    # Handle missing values - remove columns with >50% missing
    missing_pct = np.isnan(X).sum(axis=0) / X.shape[0]
    valid_cols = missing_pct < 0.5
    X_clean = X[:, valid_cols]
    feature_cols_clean = [feature_cols[i] for i in range(len(feature_cols)) if valid_cols[i]]
    
    print(f"After removing sparse indicators: {X_clean.shape[1]} indicators")
    
    # Remove rows with any remaining NaN
    valid_rows = ~np.isnan(X_clean).any(axis=1)
    X_final = X_clean[valid_rows]
    iso3_final = iso3[valid_rows] if iso3 is not None else None
    
    print(f"After removing incomplete countries: {X_final.shape[0]} countries")
    
    if X_final.shape[0] < 10 or X_final.shape[1] < 3:
        print(f"⚠ Insufficient data for PCA")
        return None
    
    # Standardize
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_final)
    
    # Determine optimal number of components
    pca_full = PCA()
    pca_full.fit(X_scaled)
    
    cumsum_variance = np.cumsum(pca_full.explained_variance_ratio_)
    n_components = min(
        np.argmax(cumsum_variance >= min_variance) + 1,
        max_components,
        X_scaled.shape[1]
    )
    n_components = max(2, n_components)
    
    print(f"\nSelected {n_components} components (explains {cumsum_variance[n_components-1]:.1%} variance)")
    
    # Fit final PCA
    pca = PCA(n_components=n_components)
    components = pca.fit_transform(X_scaled)
    
    # Print variance breakdown
    print(f"\nVariance explained by each component:")
    for i in range(n_components):
        print(f"  PC{i+1}: {pca.explained_variance_ratio_[i]:.1%}")
    
    # Interpret top 3 components
    print(f"\nComponent Interpretation (Top 5 features):")
    for i in range(min(3, n_components)):
        loadings_abs = np.abs(pca.components_[i])
        top_indices = np.argsort(loadings_abs)[-5:][::-1]
        print(f"\n  PC{i+1}:")
        for idx in top_indices:
            feature = feature_cols_clean[idx]
            loading = pca.components_[i, idx]
            print(f"    {loading:+.3f} - {feature[:60]}")
    
    # Save results
    save_pca_results(category_name, components, pca, feature_cols_clean, iso3_final)
    
    # Create visualizations
    plot_scree_plot(category_name, pca.explained_variance_ratio_, cumsum_variance[:n_components])
    
    return {
        'category': category_name,
        'n_components': n_components,
        'n_indicators': len(feature_cols_clean),
        'n_countries': X_final.shape[0],
        'variance_explained': cumsum_variance[n_components-1]
    }

def save_pca_results(category, components, pca, feature_names, iso3):
    """Save PCA results to CSV files"""
    
    # 1. Save components
    components_df = pd.DataFrame(
        components,
        columns=[f'PC{i+1}' for i in range(pca.n_components_)]
    )
    if iso3 is not None:
        components_df.insert(0, 'ISO3', iso3)
    
    components_file = OUTPUT_DIR / f'pca_components_{category}.csv'
    components_df.to_csv(components_file, index=False)
    print(f"\n✓ Saved: {components_file.name}")
    
    # 2. Save loadings
    loadings_df = pd.DataFrame(
        pca.components_.T,
        columns=[f'PC{i+1}' for i in range(pca.n_components_)],
        index=feature_names
    )
    loadings_df.insert(0, 'Indicator', feature_names)
    
    loadings_file = OUTPUT_DIR / f'pca_loadings_{category}.csv'
    loadings_df.to_csv(loadings_file, index=False)
    print(f"✓ Saved: {loadings_file.name}")
    
    # 3. Save variance
    variance_df = pd.DataFrame({
        'Component': [f'PC{i+1}' for i in range(pca.n_components_)],
        'Variance_Explained': pca.explained_variance_ratio_,
        'Cumulative_Variance': np.cumsum(pca.explained_variance_ratio_)
    })
    
    variance_file = OUTPUT_DIR / f'pca_variance_{category}.csv'
    variance_df.to_csv(variance_file, index=False)
    print(f"✓ Saved: {variance_file.name}")

def plot_scree_plot(category, variance, cumsum_variance):
    """Create scree plot"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Individual variance
    ax1.bar(range(1, len(variance)+1), variance, alpha=0.7, color='steelblue')
    ax1.set_xlabel('Principal Component', fontsize=12)
    ax1.set_ylabel('Variance Explained', fontsize=12)
    ax1.set_title(f'{category.title()}: Variance per Component', fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    
    # Cumulative variance
    ax2.plot(range(1, len(cumsum_variance)+1), cumsum_variance, 
             marker='o', linewidth=2, markersize=8, color='darkgreen')
    ax2.axhline(y=0.8, color='red', linestyle='--', label='80% threshold')
    ax2.set_xlabel('Principal Component', fontsize=12)
    ax2.set_ylabel('Cumulative Variance Explained', fontsize=12)
    ax2.set_title(f'{category.title()}: Cumulative Variance', fontsize=14, fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    ax2.set_ylim([0, 1.05])
    
    plt.tight_layout()
    
    output_file = FIG_DIR / f'pca_scree_{category}.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

# Main execution
if __name__ == '__main__':
    print("\n" + "="*70)
    print("COMPREHENSIVE PCA ANALYSIS - ALL 9 CATEGORIES")
    print("="*70)
    
    categories = [
        'economic',
        'demographics',
        'education',
        'environment',
        'health',
        'living',
        'social',
        'institutional',
        'societal'
    ]
    
    all_results = []
    total_components = 0
    total_indicators = 0
    
    for category in categories:
        result = perform_category_pca(category, min_variance=0.80, max_components=10)
        
        if result is not None:
            all_results.append(result)
            total_components += result['n_components']
            total_indicators += result['n_indicators']
    
    # Summary
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    print(f"\nCategories analyzed: {len(all_results)}/{len(categories)}")
    print(f"Total indicators reduced: {total_indicators}")
    print(f"Total principal components: {total_components}")
    print(f"Reduction ratio: {total_indicators/total_components:.1f}:1")
    
    print("\n\nPer-category breakdown:")
    print(f"{'Category':<15} {'Indicators':<12} {'Components':<12} {'Variance':<12}")
    print("-" * 60)
    for result in all_results:
        print(f"{result['category'].title():<15} {result['n_indicators']:<12} "
              f"{result['n_components']:<12} {result['variance_explained']:.1%}")
    
    print("\n" + "="*70)
    print("✓ PCA ANALYSIS COMPLETE")
    print("="*70)
    print(f"\nResults saved to: {OUTPUT_DIR}")
    print(f"Visualizations saved to: {FIG_DIR}")
