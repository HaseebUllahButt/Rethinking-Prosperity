# Rethinking Prosperity
### Comparative Analysis of Economic Growth and Human Life Wellness

> *"High national wellbeing is not accidental — it requires a symbiotic relationship between governmental efficacy and social cohesion."*

---

## Overview

This project challenges a foundational assumption of modern economics: that wealth equals wellbeing. Through 23 data visualizations spanning seven decades of global data, we trace the hidden costs of consumerism — atomized families, mental health crises, demographic collapse, and the quiet erosion of human connection in even the wealthiest nations.

The data doesn't lie. Progress has a price. This project puts it on the table.

---

## What's Inside

23 analyses across four thematic arcs:

**Economic Landscape**
Tracking GDP per capita, GNI (PPP-adjusted), and global inequality trends from 1950 to 2022 — charting who got richer, who got left behind, and how fast the gap grew.

**Social Fabric**
Examining single-person households, fertility collapse, family trust, and the structural atomization of societies as they develop economically. The Nordic paradox — high GDP, fraying social bonds — sits at the center of this section.

**Mental Health & Despair**
A scatter plot of wealth against suicide rates dismantles the comfortable assumption that prosperity buys happiness. South Korea. Japan. The middle-income trap. Development creates psychological pressures that economic statistics never capture.

**Wellbeing Determinants**
Correlation matrices and regression analyses pinpoint what actually moves the needle on human flourishing — and what quietly destroys it. Child poverty reduction carries the single strongest positive correlation with wellbeing (0.52). Suicide rate is the strongest negative predictor (−0.81).

---

## Key Findings

- Luxembourg's GDP per capita exceeds $100,000 — yet wealth concentration and social atomization follow close behind
- Single-person households exceed **40%** in Nordic countries, rising in lockstep with GDP
- Global fertility rates are falling below the replacement level of **2.1** in nearly every tracked nation — South Korea and Japan face acute demographic crisis
- Suicide rates **peak in middle-income countries**, where development pressure outpaces mental health infrastructure
- The top 10% control **50–75% of wealth** in high-inequality societies — and inequality compounds itself through capital accumulation
- Household debt exceeds **150% of income** in several wealthy nations
- Nordic countries maintain the highest wellbeing scores globally — but also show an inverse relationship between GDP growth and youth social support

---

## The Central Argument

Economic output is a necessary but deeply insufficient measure of a society's health. The data reveals two independent pillars of national wellbeing:

**Institutional Support Index (ISI)** — the state's capacity to deliver healthcare, infrastructure, education, and equity.

**Social Bonds Index (SBI)** — the strength of human connection: family cohesion, community trust, intergenerational care.

Neglect either pillar and prosperity becomes hollow. The wealthiest nations have built extraordinary institutions while quietly watching their social fabric thin. The data shows the consequences — in suicide rates, in empty apartments, in birth rates approaching zero.

---

## Data Sources

| Source | Coverage |
|---|---|
| Maddison Project | Long-run GDP estimates, 1950–2022 |
| World Development Indicators (WDI) | World Bank — economic, health, education metrics |
| World Health Organization (WHO) | Mental health, mortality, healthcare outcomes |
| OECD | Inequality, household debt, social protection |
| UN | Demographic data, fertility, urbanization |

**Methodology:** Required columns were filtered from each source. Missing values were handled through temporal interpolation where data density permitted, or removed where interpolation would distort trends. No values were fabricated or estimated beyond standard interpolation bounds.

---

## Tech Stack

- **React** — component architecture and interactive state
- **Chart.js** — all data visualizations
- **PCA (Principal Component Analysis)** — country clustering across socioeconomic dimensions (Analysis 10)

---

## The Imperative

The path forward is a dual mandate.

Governments must guarantee robust infrastructure, universal healthcare, and structural equity. That part is measurable, legible, and tractable through policy.

The harder part falls to us. A society that values connection over accumulation — that treats the quality of its relationships, not just the size of its economy, as a measure of success — cannot be legislated into existence. It has to be chosen.

This project is an invitation to choose it with open eyes.

---

*Data sources: World Bank · OECD · UN · WHO · Maddison Project*
*Built with React & Chart.js*
