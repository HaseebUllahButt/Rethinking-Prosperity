# Rethinking Prosperity

When national income grows, do people feel better? This project follows income, feelings, social ties, health and money problems in 217 countries from 1960 to 2024.

[Open the website](https://rethinking-prosperity.vercel.app) · [Read the paper (PDF)](paper/paper.pdf) · [Word version](paper/paper.docx) · [Website code](https://github.com/HaseebUllahButt/Rethinking-Prosperity-Site)

![One arrow for each country, from its first years to its last](docs/preview.png)

## The finding

Inside a country, richer years go with fewer suicides, higher life satisfaction and more social support. But daily worry, sadness and anger rose in 79 of the 126 countries whose income grew. They rose even at the same income, and much more outside high-income countries.

![Negative feelings and social support in the same countries, 2008 to 2023](paper/figures/fig2_shared_trend.png)

These are links between measures. They do not prove cause and effect.

## Where things are

- [data/panel.csv](data/panel.csv): one row for each country and year.
- [data/SOURCES.csv](data/SOURCES.csv): each source file with its publisher, address and checksum.
- [data/COVERAGE.csv](data/COVERAGE.csv): the countries and years behind each measure.
- [data/REMOVED.csv](data/REMOVED.csv): every value we took out, with the reason.
- [results](results): every test.
- [paper](paper): the draft paper and the [analysis plan](paper/ANALYSIS_PLAN.md).
- [pipeline](pipeline): the code, from download to paper.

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

## Authors

Haseeb Ullah Butt, Salar Khan, Huda Noor and Ahmed Roshan.
