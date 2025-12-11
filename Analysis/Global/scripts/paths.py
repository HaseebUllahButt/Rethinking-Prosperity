"""
Centralized path discovery and file locator for Analysis/Global notebooks.
Handles relative path resolution from any notebook location.
"""
from pathlib import Path
from typing import Optional, List
import pandas as pd


def find_notebook_root() -> Path:
    """
    Determine the notebook root by walking upward to find 'notebooks' directory.
    Returns the parent of 'notebooks' (i.e., /.../.../Global/)
    """
    cwd = Path.cwd()
    for parent in cwd.parents:
        if (parent / "notebooks").exists():
            return parent
    # Fallback: assume we're in Global or a subdirectory
    return Path(__file__).parent.parent


def find_file(relative_path: str, search_depth: int = 5) -> Optional[Path]:
    """
    Search for a file starting from the notebook root and going up to search_depth levels.
    
    Args:
        relative_path: Path relative to the notebook root (e.g., 'data/processed/snapshot_cleaned.csv')
        search_depth: Maximum number of parent levels to search
    
    Returns:
        Path object if found, None otherwise
    """
    root = find_notebook_root()
    
    # First try from root
    candidate = root / relative_path
    if candidate.exists():
        return candidate
    
    # Try from parent directories
    for i in range(1, search_depth):
        parent = root.parent
        for _ in range(i - 1):
            parent = parent.parent
        candidate = parent / relative_path
        if candidate.exists():
            return candidate
    
    return None


def load_csv(relative_path: str, fallback_search: bool = True) -> 'pd.DataFrame':
    """
    Load a CSV file, searching from notebook root and falling back to parent dirs.
    
    Args:
        relative_path: Path relative to notebook root
        fallback_search: If True, search parent directories if not found at root
    
    Returns:
        Loaded DataFrame
    
    Raises:
        FileNotFoundError if file cannot be located
    """
    import pandas as pd
    
    if fallback_search:
        file_path = find_file(relative_path)
    else:
        root = find_notebook_root()
        file_path = root / relative_path
    
    if file_path is None or not file_path.exists():
        raise FileNotFoundError(f"Cannot locate file: {relative_path}\nSearched from: {find_notebook_root()}")
    
    return pd.read_csv(file_path)


# Common data paths (relative to notebook root)
PATHS = {
    # Processed data
    'snapshot_cleaned': 'data/processed/snapshot_cleaned.csv',
    'gdp_cleaned': 'data/processed/gdp_cleaned.csv',
    'wdi_cleaned': 'data/processed/wdi_cleaned.csv',
    'country_groups': 'data/processed/country_groups.csv',
    'country_list': 'data/country_list.csv',
    
    # Raw data
    'global_classification_refined': 'data/raw/global_classification_refined.csv',
    'global_suicide_timeseries': 'data/raw/global_suicide_timeseries.csv',
    'merged_country_data': 'data/raw/merged_country_data.csv',
    'merged_data': 'data/raw/merged_data.csv',
    'wdi_extra_timeseries': 'data/raw/wdi_extra_timeseries.csv',
    'wealth_inequality': 'data/raw/wealth_inequality.csv',
    'wvs_subset': 'data/raw/wvs_subset.csv',
    'urban_timeseries': 'data/raw/urban_timeseries.csv',
    
    # Transformed/PCA data
    'pca_components_demographics': 'data/transformed/pca_components_demographics.csv',
    'pca_components_economic': 'data/transformed/pca_components_economic.csv',
    'pca_components_education': 'data/transformed/pca_components_education.csv',
    'pca_components_environment': 'data/transformed/pca_components_environment.csv',
    'pca_components_health': 'data/transformed/pca_components_health.csv',
    'pca_components_institutional': 'data/transformed/pca_components_institutional.csv',
    'pca_components_living': 'data/transformed/pca_components_living.csv',
    'pca_components_social': 'data/transformed/pca_components_social.csv',
    'pca_components_societal': 'data/transformed/pca_components_societal.csv',
    'pca_variance_demographics': 'data/transformed/pca_variance_demographics.csv',
    'pca_variance_economic': 'data/transformed/pca_variance_economic.csv',
    'pca_variance_education': 'data/transformed/pca_variance_education.csv',
    'pca_variance_environment': 'data/transformed/pca_variance_environment.csv',
    'pca_variance_health': 'data/transformed/pca_variance_health.csv',
    'pca_variance_institutional': 'data/transformed/pca_variance_institutional.csv',
    'pca_variance_living': 'data/transformed/pca_variance_living.csv',
    'pca_variance_social': 'data/transformed/pca_variance_social.csv',
    'pca_variance_societal': 'data/transformed/pca_variance_societal.csv',
    
    # Category data
    'category_demographics': 'data/processed/category_demographics.csv',
    'category_economic': 'data/processed/category_economic.csv',
    'category_education': 'data/processed/category_education.csv',
    'category_environment': 'data/processed/category_environment.csv',
    'category_health': 'data/processed/category_health.csv',
    'category_institutional': 'data/processed/category_institutional.csv',
    'category_living': 'data/processed/category_living.csv',
    'category_social': 'data/processed/category_social.csv',
    'category_societal': 'data/processed/category_societal.csv',
}


def load_data(key: str) -> 'pd.DataFrame':
    """
    Load a data file by key name. Examples:
    - load_data('snapshot_cleaned')
    - load_data('gdp_cleaned')
    - load_data('pca_components_economic')
    """
    if key not in PATHS:
        if key.startswith('pca_variance_'):
            candidate = find_notebook_root() / f'data/transformed/{key}.csv'
            if candidate.exists():
                PATHS[key] = str(candidate.relative_to(find_notebook_root()))
        if key not in PATHS:
            available = ', '.join(sorted(PATHS.keys()))
            raise KeyError(f"Unknown data key: {key}\nAvailable keys: {available}")
    
    return load_csv(PATHS[key])


if __name__ == '__main__':
    # Quick test
    print(f"Notebook root: {find_notebook_root()}")
    print(f"Available keys: {len(PATHS)}")
    try:
        snap = load_data('snapshot_cleaned')
        print(f"✓ Loaded snapshot_cleaned: {snap.shape}")
    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
