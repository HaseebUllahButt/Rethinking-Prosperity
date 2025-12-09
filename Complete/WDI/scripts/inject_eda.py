import json
import os

notebook_path = 'notebooks/EDAWDI.ipynb'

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
    "### 1. The \"Data Wealth\" Divide\n",
    "There is a strong correlation between a country's economic status and its data completeness. High-income nations (Europe, North America) often exceed **85% indicator coverage**, while Low-income and Conflict-affected states frequently drop below **40%**. This creates a structural bias in global models, where the \"Global South\" is either underrepresented or heavily reliant on estimates/interpolation.\n",
    "\n",
    "### 2. \"Hard\" vs. \"Soft\" Development Metrics\n",
    "Indicators related to the **Economy** (GDP, Trade, Debt) and **Demographics** (Population) have significantly longer and more consistent time series than **Social** or **Environmental** metrics. This reflects the historical priorities of institutions like the World Bank and IMF. Only post-2000 (aligned with MDGs/SDGs) do we see a rapid improvement in the granularity of Health, Gender, and Climate data.\n",
    "\n",
    "### 3. The \"Missing Middle\" in Time\n",
    "For many developing nations, the period from 1960-1990 is sparse. Reliable, annual time-series analysis is often only viable from **1990 onwards** for a truly global sample. Researchers must choose between a long time horizon (with few countries) or a wide country sample (starting late)."
   ]
}

# Find insertion point (Ideally after Quality Assessment, before detailed analysis or at end)
# We saw Phase 2. Let's try to find Phase 3. If not, put it after Phase 2 or at end.

insert_idx = len(nb['cells']) - 1 # Default

for i, cell in enumerate(nb['cells']):
    # Try to insert before Phase 3 if it exists
    if "Phase 3" in "".join(cell.get('source', [])):
         insert_idx = i
         break
    # Or before "Outputs" section if Phase 3 missing
    if "Outputs" in "".join(cell.get('source', [])):
         insert_idx = i
         break

nb['cells'].insert(insert_idx, new_cell)
print(f"Inserted qualitative insights at index {insert_idx}")

with open(notebook_path, 'w') as f:
    json.dump(nb, f, indent=1)
print("WDI notebook updated successfully.")
