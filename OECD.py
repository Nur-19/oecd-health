# =====================================================
# OECD HEALTH EXPENDITURE ANALYSIS
# Turkey vs OECD Peers (Interactive)
# =====================================================

import pandas as pd
import plotly.express as px
import os

# =====================================================
# LOAD DATA
# =====================================================
df = pd.read_csv("oecd_health_expenditure.csv")

# =====================================================
# CLEAN DATA
# =====================================================
df['TIME_PERIOD'] = pd.to_numeric(df['TIME_PERIOD'], errors='coerce')
df['OBS_VALUE'] = pd.to_numeric(df['OBS_VALUE'], errors='coerce')
df = df.dropna(subset=['TIME_PERIOD', 'OBS_VALUE'])

df['TIME_PERIOD'] = df['TIME_PERIOD'].astype(int)

# =====================================================
# COUNTRY GROUP
# =====================================================
countries = {
    'TUR': 'Türkiye',
    'MEX': 'Mexico',
    'CHL': 'Chile',
    'POL': 'Poland',
    'HUN': 'Hungary',
    'GRC': 'Greece'
}

# =====================================================
# =====================================================
valid_structures = (
    df[df['REF_AREA'] == 'TUR']['STRUCTURE_ID']
    .value_counts()
    .index
)

STRUCTURE_ID = valid_structures[0]
print("Kullanılan STRUCTURE_ID:", STRUCTURE_ID)

# =====================================================
# FILTER DATA
# =====================================================
df_sel = df[
    (df['STRUCTURE_ID'] == STRUCTURE_ID) &
    (df['REF_AREA'].isin(countries.keys()))
].copy()

df_sel['Country'] = df_sel['REF_AREA'].map(countries)

# =====================================================
# OECD AVERAGE
# =====================================================
df_oecd = (
    df[df['STRUCTURE_ID'] == STRUCTURE_ID]
    .groupby('TIME_PERIOD', as_index=False)['OBS_VALUE']
    .mean()
)

df_oecd['Country'] = 'OECD Average'

# =====================================================
# COMBINE
# =====================================================
df_final = pd.concat([
    df_sel[['TIME_PERIOD', 'OBS_VALUE', 'Country']],
    df_oecd
])

print("Grafik için satır sayısı:", len(df_final))

# =====================================================
# INTERACTIVE GRAPH
# =====================================================
fig = px.line(
    df_final,
    x='TIME_PERIOD',
    y='OBS_VALUE',
    color='Country',
    markers=True,
    title="Health Expenditure Trends: Turkey vs OECD Peers"
)

# =====================================================
# HIGHLIGHT TURKEY
# =====================================================
for trace in fig.data:
    if trace.name == 'Türkiye':
        trace.line.width = 5
        trace.line.color = 'crimson'
    elif trace.name == 'OECD Average':
        trace.line.width = 4
        trace.line.dash = 'dash'
        trace.line.color = 'black'
    else:
        trace.line.width = 2
        trace.opacity = 0.6

fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Health Expenditure",
    hovermode="x unified",
    template="plotly_white"
)

fig.show()
import plotly
print(plotly.__version__)


