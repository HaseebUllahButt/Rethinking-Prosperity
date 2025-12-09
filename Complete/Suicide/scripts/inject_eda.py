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
    "### 1. The Gender Paradox\n",
    "Globally, a stark paradox exists: while women report higher rates of depression and suicide *attempts*, men die by suicide **3 to 4 times more often**. This is largely attributed to the lethality of chosen methods (firearms/hanging vs. poisoning) and lower help-seeking behaviors among men.\n",
    "\n",
    "### 2. The Post-Soviet Trauma\n",
    "Eastern Europe (Russia, Lithuania, Belarus) consistently exhibits the highest male suicide rates globally. This is historically linked to the rapid collapse of social safety nets in the 1990s (\"Shock Therapy\"), combined with high rates of alcoholism and economic dislocation.\n",
    "\n",
    "### 3. The \"Despair of the Elderly\"\n",
    "Contrary to the strong media focus on youth mental health, suicide rates in most nations (especially South Korea and rural China) **peak in the 70+ age bracket**. This \"silent crisis\" is driven by poverty, social isolation, and the breakdown of traditional multigenerational family structures."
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
print("Suicide notebook updated successfully.")
