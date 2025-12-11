# Filtering to "Societal Buffer" Countries

## Position in the Overall Workflow

After constructing a harmonized, multi-source dataset covering virtually all countries and thousands of indicators, the next step in our workflow was to focus the analysis on conceptually meaningful country groups. One of the most important of these is the **"Societal Buffer"** group: countries where people rely heavily on family, community, and traditional networks in the context of **weak or limited institutional support**.

This section documents how we systematically filtered the global cleaned datasets to create a dedicated analytical panel for these countries. This corresponds to step **8** in the overall research flow: narrowing the full international dataset to category-specific subsets that precisely match our conceptual framework.

---

## From Global Panel to Societal Buffer Subset

### Conceptual Starting Point

The filtering process begins from the conceptual and empirical work described in:

- **Societal Buffer identification**: the reasoning and selection pipeline summarized in *Identifying "Societal Buffer" Countries*.
- **Final country set**: the resulting list of 36 countries and their data coverage, documented in *Societal Buffer Countries*.

In brief, these countries share the following characteristics:

- Not part of the high-income, welfare-state group typically represented by OECD well-being countries.
- Located in a **middle-income band**: above extreme poverty, but below high-income levels where comprehensive welfare states tend to emerge.
- **Lower urbanization** (typically < 70%), preserving extended family structures, village networks, and traditional forms of collective life.
- Additional signs of **limited state capacity**, such as higher inequality and gaps in basic infrastructure, nudging people toward informal social safety nets.

This combination defines the **"No Institutional Support & High Societal Support"** profile. The filtering step operationalizes this conceptual group across all data sources.

### The Final Set of Societal Buffer Countries

The analysis identifies **36 countries** that meet the conceptual criteria and have sufficient data availability across key datasets. They span multiple regions:

- **South Asia (4)**: Bangladesh, India, Pakistan, Sri Lanka
- **Southeast Asia (2)**: Cambodia, Philippines
- **Sub-Saharan Africa (13)**: Angola, Botswana, Cameroon, Comoros, Eswatini, Ghana, Kenya, Mauritania, Namibia, Nigeria, Zimbabwe, plus small states with strong communal structures
- **Latin America & Caribbean (11)**: Belize, Ecuador, Grenada, Guatemala, Guyana, Haiti, Honduras, Jamaica, Nicaragua, Paraguay, Suriname
- **North Africa & Middle East (1)**: Morocco
- **Europe & Central Asia (3)**: Bosnia and Herzegovina, Georgia, Montenegro
- **East Asia & Pacific (4)**: Fiji, Mongolia, Papua New Guinea, Samoa

Within this group, a subset of countries has **exceptionally strong data coverage** (available in at least six of the seven core datasets), including Bosnia and Herzegovina, Ecuador, Georgia, Guatemala, Jamaica, Mongolia, Montenegro, Nicaragua, Pakistan, Paraguay, Philippines, and Sri Lanka. These countries play an especially central role in the quantitative analyses.

---

## Harmonizing Country Definitions Across Sources

A key challenge in building a coherent Societal Buffer panel is that different international datasets do not always refer to countries in the same way. For the same country, one source may use a full name, another an abbreviation, and others use ISO codes.

To ensure that we consistently captured the same 36 countries across all sources, we:

1. **Defined a canonical country set**: a single, authoritative list of 36 standard country names that embodies the Societal Buffer concept.
2. **Built a comprehensive mapping of name variants**: for each canonical country, we collected common variants and abbreviations (e.g., "Bosnia and Herzegovina" vs. "Bosnia & Herzegovina"), as well as **ISO-3** and **ISO-2** country codes.
3. **Aligned each dataset to this mapping**: for every table, we identified the relevant country-identifying variables (such as labels, short names, and codes) and translated them into the canonical list.
4. **Handled special cases explicitly**: for countries whose names have changed (for example, Eswatini vs. Swaziland) or where small states might be inconsistently recorded, we treated historical and alternate labels carefully to avoid dropping valid observations.

This harmonization step is essential: it transforms multiple, partially inconsistent country representations into a **single, coherent set of 36 units** that can be followed consistently across GDP, demographic, well-being, and infrastructure data.

---

## Filtering Logic and Dataset Coverage

### Unit-Consistent Filtering

Once the cross-country mapping was in place, we applied a consistent filtering logic across all cleaned datasets:

- For every table whose rows represent **country-year observations** (for example, GDP per capita, population, urbanization, or well-being indicators), we **retained only those rows** corresponding to the 36 Societal Buffer countries.
- For demographic projections, suicide data, and other long-run series, we again restricted the panel to those 36 countries, preserving the full temporal span wherever possible.
- For metadata tables that describe indicators or time dimensions rather than specific countries (e.g., indicator definitions or generic time labels), we **kept all entries**, since they provide necessary context for interpreting the filtered country-level data.

The result is a set of mutually consistent tables in which **every country-level metric refers exclusively to the Societal Buffer group**, while shared metadata remains global.

### Data Availability Thresholds

The list of 36 countries arises from a balancing act between conceptual fit and empirical coverage. We imposed two key expectations:

1. **Conceptual coherence**: countries must fit the "Societal Buffer" profile based on income range, urbanization, and indicators of limited institutional capacity.
2. **Minimum data coverage**: countries should appear in at least **60% of the core datasets**, ensuring that we can meaningfully evaluate both economic growth and multiple dimensions of human life wellness.

Countries surpassing **85% coverage** are highlighted as especially strong cases, forming a high-quality backbone for comparative analysis. However, we deliberately kept the full list of 36 countries rather than restricting to only the most data-rich cases, in order to preserve geographic diversity and avoid over-concentration in any one region.

---

## Quality Checks and Validation

To validate the integrity of the filtered Societal Buffer panel, we performed several checks:

- **Completeness**: verifying that all 36 targeted countries are present in the key macroeconomic and demographic tables after filtering.
- **Uniqueness of mapping**: confirming that each country is mapped to a unique canonical identity across all sources, with no duplicates or ambiguous groupings.
- **Internal consistency**: checking that counts of unique countries are stable across indicators and that time series remain continuous where the original data allow.
- **Coverage diagnostics**: reviewing, for each country, how many major datasets include it, and flagging any remaining gaps for transparency.

These checks give confidence that the Societal Buffer subset is not only **conceptually well-defined**, but also **empirically robust** enough to support nuanced comparisons and exploratory work.

---

## Role in the Broader Analytical Design

The Societal Buffer panel produced by this filtering step is one of the **five core country-category subsets** used in the later stages of the project. By restricting the universe of countries to those sharing a common support structure profile, we:

- Reduce noise from fundamentally different institutional contexts.
- Enable **within-category** analyses of economic growth, wellness, and their disconnects.
- Create a stable foundation for later steps, including indicator selection, dimensionality reduction (PCA), and in-depth exploratory analyses.

In practical terms, this means that subsequent results for the Societal Buffer group—such as principal components of wellness dimensions, temporal trajectories, and interactive visualizations—are always interpreted within the context of **these 36 countries**, consistently defined and carefully filtered from the global dataset.

This filtering step thus serves as the bridge between high-level conceptual work on country typologies and the concrete, quantitative analyses that follow. It transforms an abstract category ("No Institutional Support & High Societal Support") into a **precise, reproducible empirical object** that can be interrogated from multiple analytical angles.

---

## Visualizations for This Section

To make the filtering step more tangible, we complement the narrative with a small set of focused visualizations:

- **Figure 1 – Global distribution of Societal Buffer countries**  
	A world map highlighting the 36 Societal Buffer countries, showing their wide geographic spread across South Asia, Southeast Asia, Sub-Saharan Africa, Latin America and the Caribbean, North Africa and the Middle East, Europe and Central Asia, and the East Asia–Pacific region.  
	*Illustrative asset:* `figures/societal_buffer/societal_buffer_world_map` (interactive map).

- **Figure 2 – Data coverage by country within the Societal Buffer group**  
	A bar chart displaying, for each of the 36 countries, how many of the core datasets they appear in. This visually separates countries with excellent coverage (appearing in most or all key sources) from those with more partial coverage, reinforcing the rationale for treating some cases as especially strong anchors in the analysis.  
	*Illustrative asset:* `figures/societal_buffer/societal_buffer_coverage_bar` (interactive chart).

Together, these visuals help the reader see both **where** the Societal Buffer countries sit in the world and **how well they are represented in the underlying data**, directly supporting the interpretability and credibility of the subsequent analyses.