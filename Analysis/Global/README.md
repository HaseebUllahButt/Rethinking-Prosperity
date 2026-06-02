# Global Analysis Subproject

This directory supports the *Global* stream of the WDI/DEA project, focusing on cross-country indicators, regional comparisons, and narrative visualizations derived from World Development Indicators data.

## Structure Overview

- `data/` – cleaned datasets (CSV/Parquet) used by the notebooks and scripts. Re-run the data pipeline (see `scripts/`) before refreshing the notebooks.
- `notebooks/` – exploratory and analytical notebooks; most now reference `scripts/paths.py` for consistent data access.
- `outputs/` – generated figures, tables, and exported artifacts. Keep this folder synced with what's described in `NOTEBOOKS_GUIDE.md`.
- `scripts/` – utility scripts. Highlights:
    - `paths.py` – centralizes `Path` definitions used across notebooks and helper scripts.
    - `verify_data_access.py` – checks that every file referenced by notebooks exists at runtime without loading large datasets.

## Quickstart

1. **Activate your environment:** ensure the `requirements.txt` at the workspace root is installed.
2. **Import `scripts.paths`:** notebooks and scripts should import it to resolve shared data paths.
3. **Refresh outputs:** open any notebook under `notebooks/` and re-run it; the new shared paths ensure consistent data references.
4. **Verify data access:** `python scripts/verify_data_access.py` reports missing files before you run notebooks.

## Best Practices

- Keep `scripts/paths.py` aligned with new dataset locations. Add new paths there before referencing them elsewhere.
- Point notebooks to the shared helper instead of hardcoding relative paths (see the updated `06`, `12`, and `14` notebooks for examples).
- Use `verify_data_access.py` before long notebook runs to surface any missing assets quickly.
