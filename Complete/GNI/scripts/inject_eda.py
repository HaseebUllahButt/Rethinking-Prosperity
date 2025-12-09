import json
import os

notebook_path = 'notebooks/EDA.ipynb'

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
    "### 1. Market Power vs. Living Standards\n",
    "The gap between Atlas (Exchange Rate) and PPP methodology reveals a geopolitical reality:\n",
    "- **Atlas Method**: Measures *external* power (ability to buy foreign goods/weapons). The US dominates here.\n",
    "- **PPP Method**: Measures *internal* wellbeing (cost of food/housing). China often surpasses the US here.\n",
    "This divergence explains why developing nations can feel prosperous internally while struggling to project economic power globally.\n",
    "\n",
    "### 2. The \"Tax Haven\" Distortion\n",
    "Small nations like Ireland, Luxembourg, and Singapore show GNI per capita figures that widely diverge from median household income. This \"Headquarters Effect\" occurs when multinational corporate profits pass through the national accounts, inflating the mean without necessarily raising the standard of living for the median citizen.\n",
    "\n",
    "### 3. The Middle-Income Trap\n",
    "The transition from Lower-Middle ($1k-$4k) to Upper-Middle ($4k-$13k) shows the highest friction. Many nations (Brazil, South Africa) stall here as they lose cheap labor advantages before developing high-tech competitive advantages."
   ]
}

# Find insertion point
# The notebook has "Phase 6: Summary". We should insert before that.

insert_idx = len(nb['cells']) - 1 # Default before last cell

for i, cell in enumerate(nb['cells']):
    if "Phase 6: Summary" in "".join(cell.get('source', [])):
         insert_idx = i
         break

nb['cells'].insert(insert_idx, new_cell)
print(f"Inserted qualitative insights at index {insert_idx}")

with open(notebook_path, 'w') as f:
    json.dump(nb, f, indent=1)
print("GNI notebook updated successfully.")
