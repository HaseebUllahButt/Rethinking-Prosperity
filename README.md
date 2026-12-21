# Rethinking Prosperity

When national income grows, what changes at home? This project compares economic growth with household debt, family life, social support and mental health across countries.

[Explore the charts](https://dv-proejct.vercel.app/) · [Browse the analyses](Complete) · [Read the methods](Analysis/Global/README.md)

![Rethinking Prosperity opening slide](docs/preview.png)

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
