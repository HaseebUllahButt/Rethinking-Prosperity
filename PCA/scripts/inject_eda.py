import json
import os

notebook_path = 'notebooks/PCA_Analysis.ipynb'

if not os.path.exists(notebook_path):
    print(f"Error: {notebook_path} not found.")
    exit(1)

with open(notebook_path, 'r') as f:
    nb = json.load(f)

# Define the new cell
new_cell = {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Qualitative Insights: The 5-Category Typology\n",
    "\n",
    "### 1. The \"Atomized\" Anglosphere (High Cost Cap)\n",
    "Countries like the **USA, UK, and Canada** fall into the \"Low Institutional / Low Societal\" quadrant. Here, neither the state nor the extended family effectively cushions the individual, leading to high anxiety, high debt, and the \"High Cost\" of living.\n",
    "\n",
    "### 2. The \"Demographic Strain\" of East Asia\n",
    "We distinguish a new category: **Developmental Strain** (formerly part of Paradox). Nations like **South Korea and China** have modernized so rapidly that traditional family structures collapsed *before* the welfare state fully matured. The result is the world's lowest fertility rates (0.7-1.0), as raising children becomes impossibly expensive and unsupported.\n",
    "\n",
    "### 3. Statist Individualism (The Nordic Model)\n",
    "The \"Nordic Paradox\" is not a contradiction but a design: The state provides such robust support (High ISI) that individuals *don't need* to rely on family (Low SBI). This \"Statist Individualism\" allows for high personal autonomy but risks social isolation."
   ]
}

# Find insertion point
# Insert before "Cluster Analysis" or "Conclusion" or "Outputs"

insert_idx = len(nb['cells']) - 1 # Default

for i, cell in enumerate(nb['cells']):
    # Look for "Outputs" or "Conclusion"
    if "Conclusion" in "".join(cell.get('source', [])):
         insert_idx = i
         break
    if "Outputs" in "".join(cell.get('source', [])):
         insert_idx = i
         break

nb['cells'].insert(insert_idx, new_cell)
print(f"Inserted qualitative insights at index {insert_idx}")

with open(notebook_path, 'w') as f:
    json.dump(nb, f, indent=1)
print("PCA notebook updated successfully.")
