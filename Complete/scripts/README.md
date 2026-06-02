# Utility Scripts

This directory contains general utility scripts that work across multiple datasets.

## Files

### `inspect_data.py`
**Purpose**: Inspect headers and structure of multiple raw data files (OECD, Suicide, WVS)

**Usage**:
```bash
cd scripts
python inspect_data.py
```

**Output**:
- Lists unique measures in OECD Well-Being dataset
- Shows column headers for Suicide data
- Shows column headers for WVS data

**Use Case**: Quick inspection of dataset structure before deeper analysis

---

## Related Scripts in Other Directories

### WDI Scripts (`/WDI/`)
- `check_wdi_availability.py` - Check data availability for specific countries and indicators in WDI
- `search_wdi_codes.py` - Search WDI series codes by keywords (health, education, unemployment, etc.)
- `data_processing.py` - Process and merge WDI indicators for analysis

### WVS Scripts (`/WVS/`)
- `check_wvs.py` - Check WVS country availability and search for family/trust variables
- `check_countries.py` - Check country code availability across OECD and WVS datasets

---

**Note**: All scripts use relative paths (`../data/raw/...`) and should be run from their respective directories.
