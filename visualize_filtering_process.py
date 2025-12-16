import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_context("talk")
colors = sns.color_palette("viridis", 5)

# Create output directory
output_dir = Path("visualizations/filtering")
output_dir.mkdir(parents=True, exist_ok=True)

# Data for Filtering Funnel
funnel_data = {
    'Stage': [
        'Global Dataset', 
        'Non-OECD (Excl. High Income)', 
        'Middle Income ($1.5k-$15k)', 
        'Low Urbanization (<70%)', 
        'Institutional Proxies',
        'Final Cohort'
    ],
    'Countries': [195, 157, 98, 65, 42, 36]
}

df_funnel = pd.DataFrame(funnel_data)

# 1. Filtering Funnel Visualization
plt.figure(figsize=(12, 8))
ax = sns.barplot(x='Countries', y='Stage', data=df_funnel, palette="mako")

# Add labels
for i, v in enumerate(df_funnel['Countries']):
    ax.text(v + 2, i, str(v), va='center', fontweight='bold')

plt.title('Cohort Selection Funnel: Identifying Societal Buffer Countries', fontsize=16, pad=20)
plt.xlabel('Number of Countries Remaining')
plt.ylabel('')
plt.tight_layout()
plt.savefig(output_dir / "01_selection_funnel.png", dpi=300)
plt.close()

# 2. Regional Distribution of Final Cohort
regions = {
    'Sub-Saharan Africa': 13,
    'Latin America & Caribbean': 11,
    'South Asia': 4,
    'East Asia & Pacific': 4,
    'Europe & Central Asia': 3,
    'Southeast Asia': 2,
    'Middle East & North Africa': 1
}

df_regions = pd.DataFrame(list(regions.items()), columns=['Region', 'Count'])
df_regions = df_regions.sort_values('Count', ascending=False)

plt.figure(figsize=(10, 8))
wedges, texts, autotexts = plt.pie(
    df_regions['Count'], 
    labels=df_regions['Region'], 
    autopct='%1.1f%%',
    startangle=90,
    colors=sns.color_palette("Spectral", len(regions)),
    pctdistance=0.85
)

# Draw circle for donut chart
centre_circle = plt.Circle((0,0),0.70,fc='white')
fig = plt.gcf()
fig.gca().add_artist(centre_circle)

plt.title('Geographic Distribution of Societal Buffer Cohort (n=36)', fontsize=16)
plt.tight_layout()
plt.savefig(output_dir / "02_cohort_distribution.png", dpi=300)
plt.close()

# 3. Conceptual Matrix
# Create a scatter plot simulation to show where these countries sit conceptually
np.random.seed(42)

# Generate synthetic data points for visualization purposes
n_points = 200
inst_support = np.random.uniform(0, 10, n_points)
soc_support = np.random.uniform(0, 10, n_points)

# Define the target zone (Low Inst, High Soc)
target_mask = (inst_support < 4) & (soc_support > 6)

plt.figure(figsize=(10, 10))

# Plot background points
plt.scatter(inst_support[~target_mask], soc_support[~target_mask], 
            c='lightgray', alpha=0.5, label='Other Countries')

# Plot target points
plt.scatter(inst_support[target_mask], soc_support[target_mask], 
            c='#d62728', s=100, alpha=0.8, label='Societal Buffer Cohort')

# Add quadrants
plt.axvline(x=5, color='black', linestyle='--', alpha=0.3)
plt.axhline(x=5, color='black', linestyle='--', alpha=0.3)

# Labels
plt.xlabel('Institutional Support (State Welfare)', fontsize=12)
plt.ylabel('Societal Support (Family/Community)', fontsize=12)
plt.title('Conceptual Selection Framework', fontsize=16)

# Quadrant Labels
plt.text(2.5, 2.5, 'Traditional/Struggling\n(Low Inst, Low Soc)', ha='center', alpha=0.6)
plt.text(7.5, 2.5, 'High Cost Capitalism\n(High Inst, Low Soc)', ha='center', alpha=0.6)
plt.text(7.5, 7.5, 'Nordic Model\n(High Inst, High Soc)', ha='center', alpha=0.6)
plt.text(2.5, 7.5, 'SOCIETAL BUFFER\n(Low Inst, High Soc)', ha='center', color='#d62728', fontweight='bold')

plt.legend(loc='upper right')
plt.tight_layout()
plt.savefig(output_dir / "03_conceptual_framework.png", dpi=300)
plt.close()

print("Visualizations generated in visualizations/filtering/")
