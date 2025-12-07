# OECD Wellbeing Dataset - Exclusion Documentation

## Summary

The OECD wellbeing dataset is **correctly excluded** from the `societal_buffer_v2` directory.

## Reason

- **OECD countries**: High-income economies (OECD members)
- **Societal buffer countries**: Low-to-middle income economies
- **Overlap**: 0 countries

## OECD Countries (47)

- Argentina
- Australia
- Austria
- Belgium
- Brazil
- Bulgaria
- Canada
- Chile
- Colombia
- Costa Rica
- Croatia
- Czechia
- Denmark
- Estonia
- Finland
- France
- Germany
- Greece
- Hungary
- Iceland
- Indonesia
- Ireland
- Israel
- Italy
- Japan
- Korea
- Latvia
- Lithuania
- Luxembourg
- Mexico
- Netherlands
- New Zealand
- Norway
- Peru
- Poland
- Portugal
- Romania
- Slovak Republic
- Slovenia
- South Africa
- Spain
- Sweden
- Switzerland
- Thailand
- Türkiye
- United Kingdom
- United States

## Societal Buffer Countries (36)

### By Region

**South Asia (4)**
- Bangladesh, India, Pakistan, Sri Lanka

**Southeast Asia (2)**
- Cambodia, Philippines

**Sub-Saharan Africa (13)**
- Angola, Botswana, Cameroon, Comoros, Eswatini, Ghana
- Kenya, Mauritania, Namibia, Nigeria, Zimbabwe

**Latin America & Caribbean (11)**
- Belize, Ecuador, Grenada, Guatemala, Guyana, Haiti
- Honduras, Jamaica, Nicaragua, Paraguay, Suriname

**Other Regions (6)**
- Morocco, Bosnia and Herzegovina, Georgia, Montenegro
- Fiji, Mongolia, Papua New Guinea, Samoa

## Conclusion

No changes needed to `filter_societal_buffer_v2.py`. The script correctly excludes OECD data because:

1. No societal buffer countries are OECD members
2. OECD-specific wellbeing indicators not available for target countries
3. WDI and other UN datasets provide better coverage for societal buffer countries

## For Analysis

- Use WDI indicators that cover BOTH societal buffer and institutional buffer (OECD) countries
- OECD-specific indicators can be used for comparing institutional buffer countries
- But focus primary analysis on indicators available in societal_buffer_v2 datasets
