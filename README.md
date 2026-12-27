# Rethinking Prosperity

When national income grows, do people feel better? This project follows income, feelings, social ties, health and money problems in 217 countries from 1960 to 2024.

[Open the website](https://rethinking-prosperity.vercel.app) · [Read the paper (PDF)](paper/paper.pdf) · [Word version](paper/paper.docx) · [Website code](https://github.com/HaseebUllahButt/Rethinking-Prosperity-Site)

![One arrow for each country, from its first years to its last](docs/preview.png)

## The finding

Inside a country, richer years go with fewer suicides, higher life satisfaction and more social support. But daily worry, sadness and anger rose in 79 of the 126 countries whose income grew. They rose even at the same income, and much more outside high-income countries.

We also tested two possible reasons, conflict and food prices. Together they explain about 9% of the rise, and the range runs from zero to about a quarter.

Last, we followed 128,868 people in 22 countries and Hong Kong over two survey rounds. Those who fell into money difficulty became more distressed, and those who got out of it became less distressed, in every place. This can run both ways: distressed people were also more likely to fall into money difficulty later.

![Negative feelings and social support in the same countries, 2008 to 2023](paper/figures/fig2_shared_trend.png)

These are links between measures. They do not prove cause and effect.

## Where things are

- [data/panel.csv](data/panel.csv): one row for each country and year.
- [data/SOURCES.csv](data/SOURCES.csv): each source file with its publisher, address and checksum.
- [data/RAW_FILES.sha256](data/RAW_FILES.sha256): a checksum for every raw file behind the results.
- [data/COVERAGE.csv](data/COVERAGE.csv): the countries and years behind each measure.
- [data/REMOVED.csv](data/REMOVED.csv): every value we took out, with the reason.
- [results](results): every test.
- [paper](paper): the draft paper, and the [first](paper/ANALYSIS_PLAN.md), [second](paper/ANALYSIS_PLAN_2.md) and [third](paper/ANALYSIS_PLAN_3.md) plans. The second and third were published before their tests were run, and they list every later change.
- [pipeline](pipeline): the code, from download to paper.

## Check our results

```bash
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
mkdir -p data/raw
gh release download raw-2026-12-26 --pattern '*.zip' --dir /tmp && unzip -d data/raw /tmp/raw-2026-12-26.zip
curl -fL -A Mozilla/5.0 -o data/raw/whr_panel_2005_2023.xls "https://web.archive.org/web/2024id_/https://happiness-report.s3.amazonaws.com/2024/DataForTable2.1.xls"
curl -fL -o data/raw/gfs_all_countries_wave2.csv https://osf.io/download/vrejf/
./reproduce.sh
```

This checks the raw files, runs every step again and compares all tables with the published ones. It takes about a minute.

## Use the newest data

```bash
python pipeline/download.py   # fetch the raw files (about 1.3 GB)
python pipeline/extract.py    # pull the needed tables out of the two big archives
python pipeline/build.py      # one row per country and year, in data/panel.csv
python pipeline/analyse.py    # the tests in the first plan
python pipeline/causes.py     # the tests in the second plan
python pipeline/people.py     # the tests in the third plan
python pipeline/figures.py
python pipeline/paper.py      # needs pandoc and typst
python pipeline/website.py ../Rethinking-Prosperity-Site/public/data   # data for the website
```

## Authors

Haseeb Ullah Butt, Huda Noor Ahmad, Jameel Anwar and Muhammad Ahmad.
