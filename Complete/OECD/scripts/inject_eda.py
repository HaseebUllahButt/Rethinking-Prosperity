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
    "### 1. The \"Anglo\" Real Estate Disease\n",
    "English-speaking democracies (Canada, New Zealand, Australia, UK) consistently rank worst in housing affordability (Price-to-Income ratios > 10). This reflects a structural model where housing is treated as a primary financial asset, unlike in Germany or Japan where policy suppresses appreciation to favor affordability.\n",
    "\n",
    "### 2. The Work-Leisure Trade-off\n",
    "There is a massive divergence in annual working hours between \"Consumer\" economies (USA, Korea: ~1,800+ hours) and \"Leisure\" economies (Germany, Netherlands: ~1,350 hours). European nations have effectively traded marginal GDP growth for significantly higher temporal welfare.\n",
    "\n",
    "### 3. The \"Debt-Welfare\" Paradox\n",
    "Counter-intuitively, countries with the most robust welfare states (Denmark, Netherlands) have the *highest* household debt ratios (>200%).\n",
    "- **Reason**: Strong safety nets (free health/education) and secure pensions reduce the precautionary savings motive, allowing households to leverage heavily for housing without existential risk. In contrast, US households must save for emergencies, limiting safe leverage."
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
print("OECD notebook updated successfully.")
