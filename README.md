# Rethinking Prosperity

When national income grows, what changes at home? This project compares economic growth with household debt, family life, social support and mental health across countries.

[Explore the charts](https://dv-proejct.vercel.app/) · [Browse the analyses](Complete) · [Read the methods](Analysis/Global/README.md)

![Rethinking Prosperity opening slide](docs/preview.png)

## The finding

![Negative feelings and social support in the same countries, 2008 to 2023](paper/figures/fig2_shared_trend.png)

Inside a country, richer years go with fewer suicides, higher life satisfaction and more social support. But daily worry, sadness and anger rose in 79 of the 126 countries whose income grew. The rise is separate from growth and much larger outside high-income countries.

[Read the paper (PDF)](paper/paper.pdf) · [Word version](paper/paper.docx) · [Analysis plan](paper/ANALYSIS_PLAN.md) · [All results](results)

## Rebuild everything

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python pipeline/download.py   # fetch the raw files (about 1.3 GB)
python pipeline/extract.py    # pull the needed tables out of the two big archives
python pipeline/build.py      # one row per country and year, in data/panel.csv
python pipeline/analyse.py    # every test, in results/
python pipeline/figures.py
python pipeline/paper.py      # needs pandoc and typst
python pipeline/website.py ../Rethinking-Prosperity-Site/public/data   # data for the website
python -m pytest pipeline
```

[data/SOURCES.csv](data/SOURCES.csv) lists each file with its publisher, address and checksum. [data/COVERAGE.csv](data/COVERAGE.csv) shows the countries and years behind each measure.

## Read the charts

![World GDP, GDP per person, country coverage and population from 1950 to 2022](Complete/GDP/outputs/1_global_economic_trends.png)

Start with the top two panels. Total output and output per person both rose, but population also grew. The lower left panel shows why the first decades need care. Fewer countries reported data then.

- Compare [GDP](Complete/GDP) with [income](Complete/GNI) and [wealth inequality](Complete/WealthInequality).
- Review [OECD indicators](Complete/OECD) alongside [World Values Survey responses](Complete/WVS).
- Check the [country grouping method](Complete/PCA) before comparing groups.

The project draws on the Maddison Project, World Bank, WHO, OECD, UN and World Values Survey. Years and country coverage vary by indicator. These comparisons show associations. They cannot establish cause and effect.

## Run the dashboard

The [website](website) includes its [chart data](website/public/data). Use Node.js and npm.

```bash
cd website
npm ci
npm run dev
```

Open the address that Vite prints. Visit `/global` for worldwide trends or `/groups` to compare country groups. See the [website guide](website/README.md) to refresh the data.
