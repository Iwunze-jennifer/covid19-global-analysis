# 🦠 COVID-19 Global Analysis (Year One)

### Exploratory data analysis of the first year of the pandemic, using Python

> Analysing 61,900 daily records across 212 countries to understand how COVID-19 spread, where it hit hardest, and why raw case counts can mislead.

---

## 📌 Project Overview

This project analyses the official **European Centre for Disease Prevention and Control (ECDC)** global COVID-19 dataset, covering daily case and death counts for **212 countries** from **December 2019 to December 2020** — the critical first year of the pandemic.

The aim was to move beyond headline case counts and ask sharper questions: Which continents and countries were hardest hit? How did the death rate per confirmed case vary between nations? And how does the picture change when adjusting for population size?

---

## 🎯 Key Findings

| Finding | Insight |
|---|---|
| 🌍 **71.5M cases, 1.6M deaths** in year one | Global case fatality rate (CFR) of **2.26%** |
| 🌎 **The Americas were hardest hit** (30.9M cases) | Followed by Europe (21.4M) and Asia (16.8M) |
| ⚠️ **CFR varied widely** among worst-hit nations | Italy (3.50%) and the UK (3.47%) far exceeded India (1.45%) and the US (1.84%) |
| 📊 **Population-adjusting changed the story** | The US led on raw cases, but per 100k people, Czechia (5,456) and Belgium (5,307) were proportionally harder hit |
| 📈 **Cases accelerated sharply toward year-end** | The global daily trend rose steeply in the final months of 2020 |

**Why this matters:** The gap between *absolute* and *per-capita* figures, and the variation in case fatality rates, shows that raw case counts alone give an incomplete and sometimes misleading picture — differences in testing capacity, demographics and health-system strain all shape the numbers.

---

## 🛠️ Tools & Skills Demonstrated

- **Python (pandas)** — data loading, cleaning (handling missing values, standardising columns, converting date formats), and aggregation with `groupby`
- **Python (matplotlib, seaborn)** — summary visualisations: ranked bar charts, continental comparison, case fatality analysis, per-capita ranking, and a global time-series trend
- **Analytical thinking** — distinguishing absolute vs population-adjusted measures, and interpreting case fatality rates in context

---

## 📊 Visual Highlights

### The Americas Were the Hardest-Hit Continent
![Continent comparison](visuals/fig2_continent_comparison.png)

### Case Fatality Rate Varied Widely Among Worst-Hit Nations
![Case fatality rate](visuals/fig3_case_fatality_rate.png)

### Population-Adjusted, Smaller Nations Were Hit Hardest
![Cases per capita](visuals/fig4_cases_per_capita.png)

---

## 📁 Repository Structure

```
covid19-global-analysis/
├── README.md
├── .gitignore
├── data/
│   └── covid.csv                  # ECDC global dataset
├── python/
│   ├── covid_analysis.py          # Cleaning, analysis & visualisation
│   └── main_original.py           # Original exploratory script
└── visuals/
    ├── fig1_top_countries_cases.png
    ├── fig2_continent_comparison.png
    ├── fig3_case_fatality_rate.png
    ├── fig4_cases_per_capita.png
    └── fig5_global_daily_trend.png
```

---

## 🚀 How to Reproduce

1. Clone this repository
   ```bash
   git clone https://github.com/Iwunze-jennifer/covid19-global-analysis.git
   cd covid19-global-analysis
   ```
2. Install dependencies
   ```bash
   pip install pandas numpy matplotlib seaborn
   ```
3. Run the analysis from the `python/` folder
   ```bash
   cd python
   python covid_analysis.py
   ```
   The five figures are saved into the `visuals/` folder.

---

## ⚠️ Notes & Limitations

- Confirmed case counts reflect **testing capacity**, not true infection levels — countries with limited testing (including much of Africa) will show fewer confirmed cases than the real spread.
- The dataset covers the **first year only** (to December 2020), before mass vaccination.
- Case fatality rate (deaths ÷ confirmed cases) is sensitive to testing and reporting differences and should be interpreted with care.

---

## 👤 Author

**Jennifer Iwunze**
Data Analyst — Business Intelligence, Reporting & Insights
📧 iwunzedeeva@gmail.com · 🔗 [LinkedIn](https://www.linkedin.com/in/iwunze-jennifer)

---

*Data source: European Centre for Disease Prevention and Control (ECDC).*
