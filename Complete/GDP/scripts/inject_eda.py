import json
import os

notebook_path = 'notebooks/EDA.ipynb'

with open(notebook_path, 'r') as f:
    nb = json.load(f)

# Define the new cell
new_cell = {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Qualitative Insights\n",
    "\n",
    "### 1. The \"Rich Club\" vs. The Giants\n",
    "While **China and India** dominate total GDP due to their massive populations, they do not appear in the top 30 for GDP per capita. The per capita rankings are dominated by two distinct groups:\n",
    "- **Small Financial/Tech Hubs**: Luxembourg, Singapore, Switzerland, Ireland.\n",
    "- **Resource-Rich Nations**: Qatar, UAE, Norway, USA (which is unique as a large, diversified economy that is also wealthy per capita).\n",
    "\n",
    "### 2. The Asian Ascent vs. European Stability\n",
    "Historical trends (1950-2020) reveal a stark contrast:\n",
    "- **Asia**: Shows the steepest exponential growth curve, driven by the \"East Asian Miracle\" (Japan, then Korea/Taiwan, now China).\n",
    "- **Europe**: Represents high-stability wealth. Growth is steady but slower, with a focus on comprehensive social welfare over raw GDP expansion.\n",
    "\n",
    "### 3. The \"Missing Middle\" in Africa\n",
    "Sub-Saharan Africa remains significantly underrepresented in the upper income quartiles. While growth rates (CAGR) in countries like Ethiopia and Rwanda are high, the absolute base remains low, highlighting the \"catch-up\" challenge."
   ]
}

# Find insertion point (before Phase 10)
insert_idx = -1
for i, cell in enumerate(nb['cells']):
    if "Phase 10: Summary" in "".join(cell.get('source', [])):
        insert_idx = i
        break

if insert_idx != -1:
    nb['cells'].insert(insert_idx, new_cell)
    print(f"Inserted qualitative insights at index {insert_idx}")
    
    with open(notebook_path, 'w') as f:
        json.dump(nb, f, indent=1)
    print("Notebook updated successfully.")
else:
    print("Could not find insertion point 'Phase 10: Summary'")
