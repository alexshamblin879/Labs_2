
# Create a sample visualization using the actual data to demonstrate
import pandas as pd
import altair as alt

# Load the monster data
df = pd.read_csv('monster_data.csv')

# Create a comprehensive dashboard-style visualization
# This demonstrates what the API can generate

# Chart 1: Scatter plot with color
scatter = alt.Chart(df).mark_circle(size=60).encode(
    x=alt.X('health:Q', title='Health Points'),
    y=alt.Y('attack_power:Q', title='Attack Power'),
    color=alt.Color('type:N', title='Monster Type'),
    tooltip=['name', 'type', 'health', 'attack_power', 'threat_level']
).properties(
    title='Health vs Attack Power by Type',
    width=300,
    height=250
)

# Chart 2: Bar chart
bar = alt.Chart(df).mark_bar().encode(
    x=alt.X('type:N', title='Monster Type', sort='-y'),
    y=alt.Y('count():Q', title='Count'),
    color=alt.Color('type:N', legend=None),
    tooltip=['type', 'count()']
).properties(
    title='Monster Count by Type',
    width=300,
    height=250
)

# Chart 3: Average stats
avg_stats = df.groupby('type')[['health', 'attack_power', 'defense']].mean().reset_index()
avg_stats_melted = avg_stats.melt(id_vars=['type'], var_name='stat', value_name='value')

grouped_bar = alt.Chart(avg_stats_melted).mark_bar().encode(
    x=alt.X('type:N', title='Monster Type'),
    y=alt.Y('value:Q', title='Average Value'),
    color=alt.Color('stat:N', title='Stat Type'),
    tooltip=['type', 'stat', 'value']
).properties(
    title='Average Stats by Monster Type',
    width=300,
    height=250
)

# Chart 4: Threat level distribution
threat_chart = alt.Chart(df).mark_bar().encode(
    x=alt.X('threat_level:N', title='Threat Level', sort=['Low', 'Medium', 'High', 'Critical']),
    y=alt.Y('count():Q', title='Count'),
    color=alt.Color('threat_level:N', 
                    scale=alt.Scale(domain=['Low', 'Medium', 'High', 'Critical'],
                                   range=['#90EE90', '#FFD700', '#FFA500', '#FF4500']),
                    legend=None),
    tooltip=['threat_level', 'count()']
).properties(
    title='Threat Level Distribution',
    width=300,
    height=250
)

# Combine into a 2x2 grid
dashboard = alt.vconcat(
    alt.hconcat(scatter, bar),
    alt.hconcat(grouped_bar, threat_chart)
).resolve_scale(
    color='independent'
)

# Save the dashboard
dashboard.save('example_dashboard.json')

print("✓ Example dashboard visualization created: example_dashboard.json")
print("\nThis demonstrates a 2x2 grid of visualizations:")
print("  - Top-left: Scatter plot (Health vs Attack)")
print("  - Top-right: Bar chart (Monster counts)")
print("  - Bottom-left: Grouped bar (Average stats)")
print("  - Bottom-right: Threat level distribution")
print("\nThis showcases the types of visualizations the API can generate.")
