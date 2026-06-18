"""
COVID-19 Global Analysis (ECDC dataset, Dec 2019 - Dec 2020)
Cleans the raw ECDC data and produces summary insights and visualisations.

Run from inside the python/ folder:
    python covid_analysis.py

Reads from   ../data/covid.csv
Saves figures to ../visuals/
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as mticker

# ── Theme ───────────────────────────────────────────────
sns.set_theme(style="whitegrid")
plt.rcParams['axes.titleweight'] = 'bold'
plt.rcParams['axes.titlesize'] = 13
plt.rcParams['axes.titlecolor'] = '#1F3864'

PRIMARY = '#2F5496'
ACCENT = '#C0392B'

# ── Load ────────────────────────────────────────────────
df = pd.read_csv('../data/covid.csv')
print(f"Raw shape: {df.shape}")

# ── Clean ───────────────────────────────────────────────
# Drop rows missing any field we rely on
df.dropna(subset=['dateRep', 'year', 'cases', 'deaths',
                  'countriesAndTerritories', 'popData2019', 'continentExp'],
          inplace=True)

# Standardise column names
df.rename(columns={
    'dateRep': 'Date', 'year': 'Year', 'cases': 'Cases', 'deaths': 'Deaths',
    'countriesAndTerritories': 'Country', 'popData2019': 'Population',
    'continentExp': 'Continent'
}, inplace=True)

# Proper datetime + tidy country names
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
df['Country'] = df['Country'].str.replace('_', ' ')

print(f"Cleaned shape: {df.shape}")
print(f"Countries: {df['Country'].nunique()}")
print(f"Date range: {df['Date'].min().date()} to {df['Date'].max().date()}")

# ── Summary stats ───────────────────────────────────────
total_cases = int(df['Cases'].sum())
total_deaths = int(df['Deaths'].sum())
global_cfr = total_deaths / total_cases * 100
print(f"\nTotal cases: {total_cases:,}")
print(f"Total deaths: {total_deaths:,}")
print(f"Global CFR: {global_cfr:.2f}%")

# ════════════════════════════════════════════════════════
# FIGURE 1: Top 10 countries by total cases
# ════════════════════════════════════════════════════════
top = (df.groupby('Country')[['Cases', 'Deaths']].sum()
       .sort_values('Cases', ascending=False).head(10))

fig, ax = plt.subplots(figsize=(9, 5.5))
bars = ax.barh(top.index[::-1], top['Cases'][::-1] / 1e6, color=PRIMARY, edgecolor='white')
ax.set_title('United States and India Led Confirmed Cases in Year One')
ax.set_xlabel('Total Confirmed Cases (millions)')
ax.bar_label(bars, fmt='%.1fM', padding=4, fontsize=9)
plt.tight_layout()
plt.savefig('../visuals/fig1_top_countries_cases.png', bbox_inches='tight', dpi=150)
plt.close()

# ════════════════════════════════════════════════════════
# FIGURE 2: Cases and deaths by continent
# ════════════════════════════════════════════════════════
cont = (df.groupby('Continent')[['Cases', 'Deaths']].sum()
        .sort_values('Cases', ascending=False))

fig, ax = plt.subplots(figsize=(9, 5.5))
x = np.arange(len(cont))
w = 0.4
ax.bar(x - w/2, cont['Cases'] / 1e6, w, label='Cases', color=PRIMARY)
ax.bar(x + w/2, cont['Deaths'] / 1e6, w, label='Deaths', color=ACCENT)
ax.set_xticks(x)
ax.set_xticklabels(cont.index, rotation=20)
ax.set_title('The Americas Were the Hardest-Hit Continent')
ax.set_ylabel('Count (millions)')
ax.legend()
plt.tight_layout()
plt.savefig('../visuals/fig2_continent_comparison.png', bbox_inches='tight', dpi=150)
plt.close()

# ════════════════════════════════════════════════════════
# FIGURE 3: Case Fatality Rate, top 10 case countries
# ════════════════════════════════════════════════════════
top_cfr = top.copy()
top_cfr['CFR'] = top_cfr['Deaths'] / top_cfr['Cases'] * 100
top_cfr = top_cfr.sort_values('CFR', ascending=True)

fig, ax = plt.subplots(figsize=(9, 5.5))
colors = ['#C0392B' if v >= global_cfr else '#70AD47' for v in top_cfr['CFR']]
bars = ax.barh(top_cfr.index, top_cfr['CFR'], color=colors, edgecolor='white')
ax.axvline(global_cfr, color='#1F3864', linestyle='--', linewidth=1.5,
           label=f'Global average: {global_cfr:.2f}%')
ax.set_title('Case Fatality Rate Varied Widely Among Worst-Hit Nations')
ax.set_xlabel('Case Fatality Rate (%)')
ax.bar_label(bars, fmt='%.2f%%', padding=4, fontsize=9)
ax.legend()
plt.tight_layout()
plt.savefig('../visuals/fig3_case_fatality_rate.png', bbox_inches='tight', dpi=150)
plt.close()

# ════════════════════════════════════════════════════════
# FIGURE 4: Cases per 100k population (top 10, pop > 1M)
# ════════════════════════════════════════════════════════
percap = (df.groupby('Country')
          .agg(Cases=('Cases', 'sum'), Pop=('Population', 'first'))
          .reset_index())
percap['Per100k'] = percap['Cases'] / percap['Pop'] * 100000
percap = percap[percap['Pop'] > 1_000_000].sort_values('Per100k', ascending=False).head(10)

fig, ax = plt.subplots(figsize=(9, 5.5))
bars = ax.barh(percap['Country'][::-1], percap['Per100k'][::-1],
               color='#8E44AD', edgecolor='white')
ax.set_title('Population-Adjusted, Smaller Nations Were Hit Hardest')
ax.set_xlabel('Cases per 100,000 People')
ax.bar_label(bars, fmt='%.0f', padding=4, fontsize=9)
plt.tight_layout()
plt.savefig('../visuals/fig4_cases_per_capita.png', bbox_inches='tight', dpi=150)
plt.close()

# ════════════════════════════════════════════════════════
# FIGURE 5: Global daily cases over time
# ════════════════════════════════════════════════════════
daily = df.groupby('Date')['Cases'].sum().reset_index()

fig, ax = plt.subplots(figsize=(9, 5.5))
ax.plot(daily['Date'], daily['Cases'] / 1000, color=PRIMARY, linewidth=2)
ax.fill_between(daily['Date'], daily['Cases'] / 1000, color=PRIMARY, alpha=0.15)
ax.set_title('Global Daily Cases Accelerated Sharply Toward Year-End')
ax.set_xlabel('Date')
ax.set_ylabel('Daily Confirmed Cases (thousands)')
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('../visuals/fig5_global_daily_trend.png', bbox_inches='tight', dpi=150)
plt.close()

print("\nAll five figures saved.")
