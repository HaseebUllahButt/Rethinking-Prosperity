import json
import os

notebook_path = 'notebooks/WVSEDA.ipynb'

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
    "## Qualitative Insights\n",
    "\n",
    "### 1. The Decline of Family Importance in the West\n",
    "While globally \"Family\" remains the #1 value, in Northern Europe and Anglosphere nations, the *intensity* of this value has softened relative to \"Friends\" and \"Leisure\". This marks a shift from **Survival/Procreation** values to **Self-Expression** values, where family is a choice rather than a necessity.\n",
    "\n",
    "### 2. The \"Trust Trap\"\n",
    "High-trust societies (Nordics) correlate strongly with high economic performance. Low-trust societies often fall into a \"familial trap\" where trust is limited to the kinship group, hindering broader institutional cooperation (e.g., corruption, nepotism).\n",
    "\n",
    "### 3. Secularization vs. Resurgence\n",
    "The \"Secularization Thesis\" (that modernity leads to atheism) holds for Europe and North America but *fails* globally. Religiosity is stable or rising in Africa and South Asia, creating a widening cultural divergence between the \"Secular West\" and the \"Religious Rest\"."
   ]
}

# Find insertion point (Append to end seems safest or before 'Country and year breakdowns')
# The notebook has "Correlations and quick visuals" section. 
# We can insert it at the end to serve as a conclusion/insight summary.

insert_idx = len(nb['cells'])
if insert_idx > 0:
    # Check if there is a specific good place.
    for i, cell in enumerate(nb['cells']):
         if "Country and year breakdowns" in "".join(cell.get('source', [])):
              insert_idx = i
              break

nb['cells'].insert(insert_idx, new_cell)
print(f"Inserted qualitative insights at index {insert_idx}")

with open(notebook_path, 'w') as f:
    json.dump(nb, f, indent=1)
print("WVS notebook updated successfully.")
