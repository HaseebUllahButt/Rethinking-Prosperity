# WDI_CSV Project Guide & File Map

**Global Development & Socioeconomic Data Analysis**

---

## 🗺️ Project File Map

This section details every folder and significant file in the project.

### 1. 📂 Root Directory
| File | Description |
|------|-------------|
| `PROJECT_GUIDE.md` | **Master Documentation**: The file you are reading. |
| `README.md` | High-level project overview. |
| `requirements.txt` | Python dependencies (`pandas`, `seaborn`, `pycountry`, etc.). |
| `DATA_MAP.md` | Detailed inventory of all data files and locations. |

### 2. 📂 data (Central Repository)
The single source of truth for all data.
- `data/raw/`: Read-only original data (WDI, WVS, OECD, etc.).
- `data/processed/`: Legacy processed data and backup of new topic outputs.

### 3. 📂 scripts/utils (Global Utilities)
Located in `scripts/utils/`. These sanity check the integrity of the project.
- `check_corruption.py`: Verifies corruption perception index data.
- `check_indicators.py`: Audits WDI indicator availability.
- `inspect_data.py`: General tool to print dataframe info/head.
- `check_*.py`: Various specific integrity checks (house values, UK indicators, etc.).

---

### 4. 📂 Topic Folders (Self-Contained)

#### 🌍 GDP (Global Economic Trends)
| File | Type | Description |
|------|------|-------------|
| `README.md` | Doc | Documentation for GDP analysis. |
| `run.sh` | Bash | Executes `EDA.ipynb`. |
| `data/merged_country_data.csv` | Data | Merged GDP + Population dataset (1950-2022). |
| `data/pop_long.csv` | Data | Long-format population time series. |
| `notebooks/EDA.ipynb` | NB | Main analysis: GDP rankings, growth rates, regional trends. |
| `scripts/` | Dir | (Internal helper scripts if any). |
| `outputs/*.png` | IMG | 8 Visualizations (Regional GDP, Growth Rates, etc.). |

#### 🏙️ Urban (Urbanization)
| File | Type | Description |
|------|------|-------------|
| `README.md` | Doc | Documentation for Urban analysis. |
| `run.sh` | Bash | Executes `notebooks/Urbananalysis.ipynb`. |
| `data/urban_timeseries.csv` | Data | Detailed DEGURBA category time series (City, Town, Rural). |
| `data/urban_national_timeseries.csv` | Data | Aggregated national urbanization rates. |
| `notebooks/Urbananalysis.ipynb` | NB | Analysis of rural-to-urban shifts and DEGURBA categories. |

#### 📊 WDI (World Development Indicators)
| File | Type | Description |
|------|------|-------------|
| `README.md` | Doc | Documentation for WDI analysis. |
| `run.sh` | Bash | Executes `notebooks/EDAWDI.ipynb`. |
| `data/WDI_cleaned_interpolated.csv` | Data | **Master Dataset**: 117 MB cleaned WDI data (gap-filled). |
| `data/WDI_long_format.csv` | Data | Optimized long-format version for plotting. |
| `notebooks/EDAWDI.ipynb` | NB | Comprehensive EDA of 1,440+ indicators. |
| `scripts/` | Dir | `search_wdi_codes.py` (Helper to find specific indicators). |

#### 🧠 WVS (World Values Survey)
| File | Type | Description |
|------|------|-------------|
| `README.md` | Doc | Documentation for WVS analysis. |
| `run.sh` | Bash | Executes `notebooks/WVSEDA.ipynb`. |
| `data/WVS_English_Labels.csv` | Data | **Master Dataset**: 1.4 GB survey data (English labels). |
| `data/filtered_wvs_variables.csv` | Data | Small subset focus on Trust, Family, Politics. |
| `notebooks/WVSEDA.ipynb` | NB | Main analysis of cultural values and trust. |
| `notebooks/Mapping.ipynb` | NB | Maps variable codes to human-readable names. |
| `hanji.py` | Py | Utility to parse variable PDF report (extracts labels). |

#### 🏡 OECD (Wellbeing)
| File | Type | Description |
|------|------|-------------|
| `README.md` | Doc | Documentation for OECD analysis. |
| `run.sh` | Bash | Executes `notebooks/EDA.ipynb`. |
| `data/debt_household.csv` | Data | Processed household debt indicators. |
| `notebooks/EDA.ipynb` | NB | Analysis of housing, work-life balance, and wellbeing. |

#### 🎗️ Suicide (Mental Health)
| File | Type | Description |
|------|------|-------------|
| `README.md` | Doc | Documentation for Suicide trends analysis. |
| `run.sh` | Bash | Executes `notebooks/EDA.ipynb`. |
| `data/global_suicide_timeseries.csv` | Data | Standardized time series merging WHO and GBD sources. |
| `notebooks/EDA.ipynb` | NB | Global trends, gender gaps, and age patterns. |
| `notebooks/suicideAnalysis.ipynb` | NB | (Alternative/Draft analysis notebook). |

#### 💰 GNI (Income Comparison)
| File | Type | Description |
|------|------|-------------|
| `README.md` | Doc | Documentation for GNI analysis. |
| `run.sh` | Bash | Executes `notebooks/EDA.ipynb`. |
| `notebooks/EDA.ipynb` | NB | Comparison of Atlas vs PPP income methods. |
| `notebooks/GNI_explore.ipynb` | NB | Exploratory notebook for GNI data structures. |

#### 📉 WealthInequality (WID)
| File | Type | Description |
|------|------|-------------|
| `README.md` | Doc | Documentation for Inequality analysis. |
| `run.sh` | Bash | Orchestrator: Runs processing script -> Runs EDA. |
| `scripts/process_wid.py` | Py | **Crucial**: Processes raw 5.7GB WID data into manageable CSVs. |
| `scripts/run_processing.sh` | Bash | Wrapper to run the python processing script. |
| `data/wealth_inequality.csv` | Data | Extracted top 10% and 1% wealth shares. |
| `notebooks/EDA.ipynb` | NB | Visualization of global inequality trends. |

#### 🧩 PCA (Country Classification)
| File | Type | Description |
|------|------|-------------|
| `README.md` | Doc | Documentation for Country Classification (ISI vs SBI). |
| `run.sh` | Bash | **Pipeline**: Runs 4 scripts sequentially + Notebook. |
| `scripts/process_strain_indicators.py`| Py | Step 1: Calculates ISI/SBI scores from raw data. |
| `scripts/run_pca.py` | Py | Step 2: performs PCA and K-Means clustering. |
| `scripts/split_paradox.py` | Py | Step 3: Refines the "Paradox" cluster. |
| `scripts/create_clean_viz.py` | Py | Step 4: Generates the quadrant visualization. |
| `data/global_classification.csv` | Data | **Final Output**: Every country's assigned category. |
| `notebooks/PCA_Analysis.ipynb` | NB | Interactive exploration of the classification results. |
| `outputs/country_grouping.png` | IMG | Main 4-quadrant scatter plot. |

---

## 🏃‍♂️ Usage Instructions

### General Workflow
For any folder:
1. `cd [Folder_Name]`
2. `bash run.sh` (Runs the automated pipeline for that folder)
3. View results in `outputs/`

### Jupyter Notebooks
To explore interactively:
1. `jupyter notebook notebooks/EDA.ipynb` (or specific notebook name)

---

