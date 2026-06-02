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
    "### 1. The \"Elephant Curve\"\n",
    "Global growth analysis reveals a distinct pattern:\n",
    "- **Boom**: The Global Middle Class (mostly Asia) saw massive income growth.\n",
    "- **Boom**: The Global Top 1% (Western Elite) saw massive wealth concentration.\n",
    "- **Stagnation**: The Western Working Class (80th-90th percentiles globally) saw almost no real income growth.\n",
    "This \"Elephant Curve\" (popularized by Milanovic) correlates strongly with the rise of populism in developed democracies.\n",
    "\n",
    "### 2. The \"Latin Trap\" vs. \"Nordic Compress\"\n",
    "A persistent historical divergence remains:\n",
    "- **Latin America/Southern Africa** (Brazil, South Africa) maintain Gini coefficients > 0.60, driven by colonial land legacies that democracy has failed to redistribute.\n",
    "- **Nordic Nations** remain unique with Gini < 0.30, achieved not just by tax redistribution but by \"pre-tax compression\" (strong unions compressing wage disparity).\n",
    "\n",
    "### 3. Capitalism without Capitalists?\n",
    "China, despite its political structure, has seen its Top 1% wealth share skyrocket from <15% (1980s) to ~30% (2020s), rapidly converging with US levels. This suggests that structural forces of capital accumulation operate similarly under State Capitalism as they do under Market Capitalism."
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
print("WealthInequality notebook updated successfully.")
