import json
import os

notebook_path = 'notebooks/Urbananalysis.ipynb'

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
    "### 1. The \"Definition Gap\": UN WUP vs. DEGURBA\n",
    "There is a consistent discrepancy between UN World Urbanization Prospects (WUP) and DEGURBA data.\n",
    "- **The Gap**: UN WUP estimates are consistently **15-25% higher** than DEGURBA estimates.\n",
    "- **The Cause**: UN WUP relies on *national definitions* (administrative), while DEGURBA uses a standardized *population density grid*.\n",
    "- **Implication**: \"Political urbanization\" is outpacing \"Physical urbanization\".\n",
    "\n",
    "### 2. High-Density vs. Sprawl\n",
    "DEGURBA distinguishes between:\n",
    "- **Cities**: High-density clusters (>1,500 inhabitants/km²).\n",
    "- **Towns & Semi-Dense Areas**: The fastest-growing category.\n",
    "- **Rural Areas**: Still home to nearly half the world's population by strict density standards.\n",
    "\n",
    "### 3. Regional Divergence\n",
    "- **Asia & Africa**: Largest gaps between national claims and physical density.\n",
    "- **Europe & Americas**: High alignment."
   ]
}

# Find insertion point (append to end if no specific marker found, or before last cell)
# For Urban, we saw it ends with a text output cell about discrepancies. We should put this BEFORE that or near the end.
# Let's verify the cells.
# If we can't find a specific marker, we'll append it before the last cell (usually summary/save).

insert_idx = len(nb['cells']) - 1 # Default before last cell

for i, cell in enumerate(nb['cells']):
    # Look for "WHY THE DISCREPANCY?" output or similar logic
    if "WHY THE DISCREPANCY" in "".join(str(output) for output in cell.get('outputs', [])):
         insert_idx = i
         break 
    if "WHY THE DISCREPANCY" in "".join(cell.get('source', [])):
         insert_idx = i
         break

nb['cells'].insert(insert_idx, new_cell)
print(f"Inserted qualitative insights at index {insert_idx}")

with open(notebook_path, 'w') as f:
    json.dump(nb, f, indent=1)
print("Urban notebook updated successfully.")
