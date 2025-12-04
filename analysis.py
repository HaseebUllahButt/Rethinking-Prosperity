import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns
import sys

INPUT_PATH = '/home/haseeb/Downloads/WDI_CSV/data/processed/final_dataset_grouping.csv'
PLOT_PATH = '/home/haseeb/Downloads/WDI_CSV/data/processed/grouping_plot.png'

GROUPS = {
    'POL': 'Ideal (High Inst, High Soc)', 'ISL': 'Ideal (High Inst, High Soc)',
    'DEU': 'Paradox (High Inst, Low Soc)', 'SWE': 'Paradox (High Inst, Low Soc)',
    'USA': 'High Cost Cap (Low Inst, Low Soc)', 'GBR': 'High Cost Cap (Low Inst, Low Soc)',
    'IND': 'Traditional (Low Inst, High Soc)', 'PAK': 'Traditional (Low Inst, High Soc)', 'BGD': 'Traditional (Low Inst, High Soc)',
    'CHN': 'Transition (Fast Prog)', 'JPN': 'Transition (Fast Prog)', 'KOR': 'Transition (Fast Prog)'
}

def run_analysis():
    print("Loading Data...")
    try:
        df = pd.read_csv(INPUT_PATH)
    except FileNotFoundError:
        print(f"File not found: {INPUT_PATH}")
        return

    # Assign Groups
    df['Group'] = df['Country'].map(GROUPS)
    
    # Transformations
    # ISI
    # Health: Inverse Out of Pocket. High = Good Support.
    df['ISI_Health'] = -1 * df['Out_of_Pocket_Perc'] 
    # Edu: Public Exp. High = Good Support.
    df['ISI_Edu'] = df['Pub_Ed_Exp_GDP_Perc']        
    # Fin: Inverse Unemp. High = Good Security.
    df['ISI_Fin'] = -1 * df['Unemployment_Rate']     
    
    # FCI
    # Social: Vulnerable Employment. 
    # Hypothesis: High Vuln Emp = High Informal/Family Support (Traditional).
    # So High Value = High Cohesion.
    df['FCI_Social'] = df['Vulnerable_Emp_Perc']     
    
    # Inst: Inverse Hospital Beds.
    # Hypothesis: High Beds = High Institutionalization = Low Family Reliance.
    # So High Value (Low Beds) = High Cohesion.
    df['FCI_Inst'] = -1 * df['Inst_Beds_per_1000']   
    
    # Standardize
    scaler = StandardScaler()
    isi_cols = ['ISI_Health', 'ISI_Edu', 'ISI_Fin']
    fci_cols = ['FCI_Social', 'FCI_Inst']
    
    # Drop NaNs
    analysis_df = df.dropna(subset=isi_cols + fci_cols).copy()
    
    if analysis_df.empty:
        print("No data for analysis.")
        return

    df_std = analysis_df.copy()
    df_std[isi_cols] = scaler.fit_transform(analysis_df[isi_cols])
    df_std[fci_cols] = scaler.fit_transform(analysis_df[fci_cols])
    
    # PCA
    print("Running PCA...")
    pca_isi = PCA(n_components=1)
    analysis_df['ISI_Score'] = pca_isi.fit_transform(df_std[isi_cols])
    print(f"ISI Explained Variance: {pca_isi.explained_variance_ratio_}")
    print(f"ISI Loadings: {pca_isi.components_}")
    
    pca_fci = PCA(n_components=1)
    analysis_df['FCI_Score'] = pca_fci.fit_transform(df_std[fci_cols])
    print(f"FCI Explained Variance: {pca_fci.explained_variance_ratio_}")
    print(f"FCI Loadings: {pca_fci.components_}")
    
    # Aggregate by Country for Plotting (Mean position over years)
    df_country = analysis_df.groupby(['Country', 'Group'])[['ISI_Score', 'FCI_Score']].mean().reset_index()
    
    # Plot
    print("Generating Plot...")
    plt.figure(figsize=(14, 10))
    sns.set_style("whitegrid")
    
    # Define markers for groups if possible, or just colors
    sns.scatterplot(data=df_country, x='ISI_Score', y='FCI_Score', hue='Group', style='Group', s=300, palette='deep')
    
    # Add labels
    for i, row in df_country.iterrows():
        plt.text(row['ISI_Score']+0.1, row['FCI_Score'], row['Country'], fontsize=12, fontweight='bold')
        
    plt.title('Country Grouping: Institutional Support (ISI) vs. Family Cohesion (FCI)', fontsize=16)
    plt.xlabel('Institutional Support Index (ISI) \n <-- Low Support | High Support -->', fontsize=12)
    plt.ylabel('Family Cohesion Index (FCI) \n <-- Low Cohesion | High Cohesion -->', fontsize=12)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', borderaxespad=0.)
    
    plt.tight_layout()
    plt.savefig(PLOT_PATH)
    print(f"Saved plot to {PLOT_PATH}")

if __name__ == "__main__":
    run_analysis()
