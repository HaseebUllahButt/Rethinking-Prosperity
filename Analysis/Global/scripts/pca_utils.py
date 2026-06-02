"""
PCA utility functions for dimensionality reduction
"""

import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


def perform_pca(df, feature_cols, n_components='auto', min_variance=0.80, scale=True):
    """
    Perform PCA on specified features
    
    Args:
        df: Input dataframe
        feature_cols: List of feature column names
        n_components: Number of components ('auto' or int 2-10)
        min_variance: Minimum cumulative variance to explain (for 'auto')
        scale: Whether to standardize features first
    
    Returns:
        Dictionary with PCA results
    """
    # Select and prepare data
    data = df[feature_cols].dropna()
    
    print(f"\n{'='*60}")
    print(f"PCA ANALYSIS")
    print(f"{'='*60}")
    print(f"Input features: {len(feature_cols)}")
    print(f"Valid samples: {len(data)} (from {len(df)} total)")
    
    # Standardize features
    if scale:
        scaler = StandardScaler()
        data_scaled = scaler.fit_transform(data)
        print(f"✓ Features standardized (mean=0, std=1)")
    else:
        data_scaled = data.values
        scaler = None
    
    # Determine optimal components
    if n_components == 'auto':
        # Fit PCA with all components first
        pca_full = PCA()
        pca_full.fit(data_scaled)
        
        cumsum_var = np.cumsum(pca_full.explained_variance_ratio_)
        n_components = np.argmax(cumsum_var >= min_variance) + 1
        n_components = min(max(n_components, 2), 10)  # Between 2-10
        
        print(f"\n✓ Auto-selected {n_components} components")
        print(f"  (explains {cumsum_var[n_components-1]:.1%} of variance)")
    
    # Perform final PCA
    pca = PCA(n_components=n_components)
    transformed = pca.fit_transform(data_scaled)
    
    # Create results
    results = {
        'pca': pca,
        'scaler': scaler,
        'transformed': transformed,
        'feature_cols': feature_cols,
        'n_components': n_components,
        'explained_variance': pca.explained_variance_ratio_,
        'cumulative_variance': np.cumsum(pca.explained_variance_ratio_),
        'loadings': pd.DataFrame(
            pca.components_.T,
            columns=[f'PC{i+1}' for i in range(n_components)],
            index=feature_cols
        )
    }
    
    # Print summary
    print(f"\nPCA Results:")
    print(f"  Components: {n_components}")
    print(f"  Total variance explained: {results['cumulative_variance'][-1]:.1%}")
    print(f"\n  Variance by component:")
    for i in range(n_components):
        print(f"    PC{i+1}: {pca.explained_variance_ratio_[i]:.1%}")
    
    return results


def get_optimal_components(data, max_components=10, variance_threshold=0.80):
    """
    Determine optimal number of PCA components using scree plot and variance threshold
    
    Args:
        data: Scaled feature matrix
        max_components: Maximum components to consider
        variance_threshold: Minimum cumulative variance
    
    Returns:
        Optimal number of components
    """
    pca = PCA(n_components=min(max_components, data.shape[1]))
    pca.fit(data)
    
    cumsum_var = np.cumsum(pca.explained_variance_ratio_)
    
    # Find elbow point (where adding components yields diminishing returns)
    n_by_threshold = np.argmax(cumsum_var >= variance_threshold) + 1
    n_optimal = min(max(n_by_threshold, 2), max_components)
    
    return n_optimal, cumsum_var


def interpret_components(pca_results, top_n=5):
    """
    Interpret PCA components by showing top contributing features
    
    Args:
        pca_results: Results dictionary from perform_pca
        top_n: Number of top features to show per component
    
    Returns:
        Dictionary with interpretation for each component
    """
    loadings = pca_results['loadings']
    n_components = pca_results['n_components']
    
    print(f"\n{'='*60}")
    print(f"COMPONENT INTERPRETATION")
    print(f"{'='*60}")
    
    interpretations = {}
    
    for i in range(n_components):
        pc_name = f'PC{i+1}'
        pc_loadings = loadings[pc_name].abs().sort_values(ascending=False)
        
        print(f"\n{pc_name} ({pca_results['explained_variance'][i]:.1%} variance):")
        print(f"  Top {top_n} contributing features:")
        
        interpretation = {}
        for j, (feature, loading) in enumerate(pc_loadings.head(top_n).items(), 1):
            actual_loading = loadings.loc[feature, pc_name]
            direction = "+" if actual_loading > 0 else "-"
            print(f"    {j}. {feature}: {abs(actual_loading):.3f} ({direction})")
            interpretation[feature] = actual_loading
        
        interpretations[pc_name] = interpretation
    
    return interpretations


def save_pca_results(pca_results, output_dir, category_name):
    """
    Save PCA results to files
    
    Args:
        pca_results: Results dictionary from perform_pca
        output_dir: Output directory path
        category_name: Name of indicator category (e.g., 'economic', 'health')
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Save loadings
    loadings_file = output_dir / f'pca_loadings_{category_name}.csv'
    pca_results['loadings'].to_csv(loadings_file)
    print(f"\n✓ Saved loadings: {loadings_file.name}")
    
    # Save explained variance
    variance_df = pd.DataFrame({
        'Component': [f'PC{i+1}' for i in range(pca_results['n_components'])],
        'Variance_Explained': pca_results['explained_variance'],
        'Cumulative_Variance': pca_results['cumulative_variance']
    })
    variance_file = output_dir / f'pca_variance_{category_name}.csv'
    variance_df.to_csv(variance_file, index=False)
    print(f"✓ Saved variance: {variance_file.name}")
    
    # Save transformed data (principal components)
    pc_cols = [f'PC{i+1}' for i in range(pca_results['n_components'])]
    transformed_df = pd.DataFrame(
        pca_results['transformed'],
        columns=pc_cols
    )
    transformed_file = output_dir / f'pca_components_{category_name}.csv'
    transformed_df.to_csv(transformed_file, index=False)
    print(f"✓ Saved components: {transformed_file.name}")
    
    print(f"\n✓ All PCA results saved to: {output_dir}/")


def plot_scree_plot(pca_results, save_path=None):
    """
    Create scree plot showing variance explained by each component
    
    Args:
        pca_results: Results dictionary from perform_pca
        save_path: Optional path to save plot
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    n_comp = pca_results['n_components']
    components = range(1, n_comp + 1)
    
    # Individual variance
    ax1.bar(components, pca_results['explained_variance'], alpha=0.7, color='steelblue')
    ax1.set_xlabel('Principal Component')
    ax1.set_ylabel('Variance Explained')
    ax1.set_title('Scree Plot: Variance by Component')
    ax1.set_xticks(components)
    ax1.grid(True, alpha=0.3)
    
    # Cumulative variance
    ax2.plot(components, pca_results['cumulative_variance'], 
             marker='o', linewidth=2, markersize=8, color='darkgreen')
    ax2.axhline(y=0.80, color='r', linestyle='--', label='80% threshold')
    ax2.set_xlabel('Principal Component')
    ax2.set_ylabel('Cumulative Variance Explained')
    ax2.set_title('Cumulative Variance Explained')
    ax2.set_xticks(components)
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    ax2.set_ylim([0, 1.05])
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Saved scree plot: {save_path}")
    
    return fig


def plot_loadings_heatmap(pca_results, save_path=None):
    """
    Create heatmap of PCA loadings
    
    Args:
        pca_results: Results dictionary from perform_pca
        save_path: Optional path to save plot
    """
    fig, ax = plt.subplots(figsize=(10, max(8, len(pca_results['feature_cols']) * 0.3)))
    
    sns.heatmap(
        pca_results['loadings'],
        cmap='RdBu_r',
        center=0,
        annot=True,
        fmt='.2f',
        cbar_kws={'label': 'Loading'},
        ax=ax
    )
    
    ax.set_title('PCA Loadings Heatmap', fontsize=14, fontweight='bold')
    ax.set_xlabel('Principal Components')
    ax.set_ylabel('Features')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Saved loadings heatmap: {save_path}")
    
    return fig
