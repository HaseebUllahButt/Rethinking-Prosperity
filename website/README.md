# Prosperity Paradox - React Website

A modern React + Vite + Tailwind CSS website for exploring the relationship between GDP growth, inequality, and human wellbeing across 288 countries (1950-2023).

## Quick Start

### 1. Prepare Data (One-time setup)

```bash
# From the website directory
python setup_data.py
```

This extracts data from the parent project and populates `/public/data/` with:
- `groups.json` - Data for all 5 country groups
- `global.json` - Global aggregated trends
- `suicide.json` - Suicide rate timeseries
- `classification.json` - Country classifications

The website is then **completely self-contained** - no external data dependencies.

### 2. Install Dependencies

```bash
npm install
```

### 3. Run Development Server

```bash
npm run dev
```

Opens at `http://localhost:3000`

### 4. Build for Production

```bash
npm run build
```

Output in `/dist/`

## Project Structure

```
website/
├── public/
│   └── data/               # Extracted JSON data files (created by setup_data.py)
│       ├── groups.json
│       ├── global.json
│       ├── suicide.json
│       └── classification.json
├── src/
│   ├── components/
│   │   ├── Navigation.jsx  # Header nav
│   │   └── Charts.jsx      # Recharts wrappers
│   ├── pages/
│   │   ├── Home.jsx        # Landing page with 5 groups
│   │   ├── GlobalEDA.jsx   # Global trends visualization
│   │   ├── GroupDiscovery.jsx # Browse all groups
│   │   ├── GroupAnalysis.jsx  # Individual group deep-dive
│   │   └── KeyInsights.jsx    # Synthesis and policy implications
│   ├── hooks/
│   │   └── useData.js      # Custom hook for data loading
│   ├── App.jsx             # Router setup
│   ├── main.jsx            # Entry point
│   └── index.css           # Global styles
├── index.html              # HTML template
├── vite.config.js          # Vite configuration
├── tailwind.config.js      # Tailwind configuration
├── postcss.config.js       # PostCSS configuration
├── package.json            # Dependencies
└── setup_data.py           # Data extraction script
```

## Features

- ✅ **5 Country Groups** - High Cost Capitalism, Traditional, Nordic Paradox, Developmental Strain, Ideal
- ✅ **Global EDA** - Trends across all indicators 1950-2023
- ✅ **Group Comparison** - Side-by-side comparison table
- ✅ **Deep-Dive Analysis** - Individual group trends and policy implications
- ✅ **Key Insights** - Synthesis of findings and recommendations
- ✅ **Responsive Design** - Works on all devices with Tailwind CSS
- ✅ **Interactive Charts** - Recharts library for data visualization

## Pages

### Home (`/`)
- Introduction to the Prosperity Paradox
- Overview of all 5 groups
- Key statistics (288 countries, 73 years, 5 groups)

### Global EDA (`/global`)
- Global average statistics
- Trend charts for all indicators over time
- Key insights about global patterns

### Group Discovery (`/groups`)
- Browse all 5 country groups
- Quick comparison table
- Click-through to individual group analysis

### Group Analysis (`/group/:groupName`)
- Detailed group description and problem statement
- Key metrics and statistics
- Trend charts specific to group
- Key issues and characteristics
- Policy implications
- List of all countries in group

### Key Insights (`/insights`)
- 7 major findings from the analysis
- The formula: GDP + Institutions + Community
- Policy recommendations for each group

## Data

The website uses extracted JSON files that are completely independent from the main project:

- **Groups Data**: Statistics and trends for each of 5 groups
- **Global Data**: Aggregated global statistics and trends
- **Suicide Data**: Historical suicide rate timeseries
- **Classification**: Mapping of countries to groups

To update data after changes in the main project:
```bash
python setup_data.py
```

## Styling

- **Tailwind CSS**: Utility-first CSS framework
- **Custom Colors**: Group-specific colors (red for HCC, green for Traditional, etc.)
- **Responsive**: Mobile-first design adapts to all screen sizes
- **Dark-aware**: Supports light theme (can extend to dark mode)

## Technologies

- **React 18** - UI framework
- **Vite** - Build tool (fast refresh, optimized builds)
- **Tailwind CSS** - Utility CSS framework
- **React Router** - Client-side routing
- **Recharts** - React charting library
- **Axios** - HTTP client (for future API integration)

## Future Enhancements

- [ ] Interactive 3D PCA scatter plot for group clustering
- [ ] Country-level detail pages
- [ ] Comparison mode: select 2-3 countries/groups to compare
- [ ] Download data as CSV/JSON
- [ ] Filter and search functionality
- [ ] Dark mode support
- [ ] Export visualizations as PNG/SVG
- [ ] Time-slider to animate trends
- [ ] API backend for real-time data updates

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+

## License

Part of the Prosperity Paradox research project.

## Questions?

See the main project README or check individual data files in `/public/data/` for methodology details.
