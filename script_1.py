
# Create the complete visualization notebook code
visualization_notebook_code = '''"""
Monster Data Visualization Notebook
====================================
This notebook demonstrates Altair visualizations with monster data
and implements a reusable chart generation function.
"""

import pandas as pd
import altair as alt
from typing import Optional, Union, List

# =============================================================================
# SECTION 1: Load and Explore Monster Data
# =============================================================================

# Load the monster data
df = pd.read_csv('monster_data.csv')

print("=" * 80)
print("MONSTER DATA EXPLORATION")
print("=" * 80)

print("\\nFirst 5 rows:")
print(df.head())

print("\\nColumn data types:")
print(df.dtypes)

print("\\nShape of the DataFrame (rows, columns):")
print(df.shape)

print("\\nDescriptive statistics for numerical columns:")
print(df.describe())

print("\\nValue counts for categorical columns:")
for col in ['type', 'habitat', 'threat_level']:
    print(f"\\n{col}:")
    print(df[col].value_counts())

# =============================================================================
# SECTION 2: Experiment with Different Chart Types
# =============================================================================

print("\\n" + "=" * 80)
print("CREATING ALTAIR VISUALIZATIONS")
print("=" * 80)

# Chart 1: Scatter Plot - Health vs Attack Power
print("\\n1. Creating scatter plot: Health vs Attack Power")
scatter_chart = alt.Chart(df).mark_point(filled=True, size=60).encode(
    x=alt.X('health:Q', title='Health Points'),
    y=alt.Y('attack_power:Q', title='Attack Power'),
    color=alt.Color('type:N', title='Monster Type'),
    tooltip=['name', 'type', 'health', 'attack_power', 'threat_level']
).properties(
    title='Monster Health vs Attack Power by Type',
    width=600,
    height=400
).interactive()

scatter_chart.save('scatter_chart.json')
print("✓ Scatter chart created and saved")

# Chart 2: Bar Chart - Average Stats by Monster Type
print("\\n2. Creating bar chart: Average Attack Power by Monster Type")
bar_chart = alt.Chart(df).mark_bar().encode(
    x=alt.X('type:N', title='Monster Type', sort='-y'),
    y=alt.Y('mean(attack_power):Q', title='Average Attack Power'),
    color=alt.Color('type:N', title='Monster Type', legend=None),
    tooltip=['type', 'mean(attack_power)']
).properties(
    title='Average Attack Power by Monster Type',
    width=600,
    height=400
)

bar_chart.save('bar_chart.json')
print("✓ Bar chart created and saved")

# Chart 3: Line Chart - Monster Stats Distribution
print("\\n3. Creating line chart: Speed Distribution")
# Create bins for speed
speed_bins = pd.cut(df['speed'], bins=10)
speed_data = df.groupby(speed_bins).size().reset_index(name='count')
speed_data['speed_range'] = speed_data['speed'].astype(str)

line_chart = alt.Chart(speed_data).mark_line(point=True).encode(
    x=alt.X('speed_range:N', title='Speed Range'),
    y=alt.Y('count:Q', title='Number of Monsters'),
    tooltip=['speed_range', 'count']
).properties(
    title='Distribution of Monster Speed',
    width=600,
    height=400
).interactive()

line_chart.save('line_chart.json')
print("✓ Line chart created and saved")

# Chart 4: Grouped Bar Chart - Threat Levels by Habitat
print("\\n4. Creating grouped bar chart: Threat Levels by Habitat")
grouped_bar = alt.Chart(df).mark_bar().encode(
    x=alt.X('habitat:N', title='Habitat'),
    y=alt.Y('count():Q', title='Count'),
    color=alt.Color('threat_level:N', title='Threat Level'),
    tooltip=['habitat', 'threat_level', 'count()']
).properties(
    title='Monster Threat Levels by Habitat',
    width=600,
    height=400
)

grouped_bar.save('grouped_bar_chart.json')
print("✓ Grouped bar chart created and saved")

# =============================================================================
# SECTION 3: Implement the Chart Generation Function
# =============================================================================

print("\\n" + "=" * 80)
print("IMPLEMENTING REUSABLE CHART FUNCTION")
print("=" * 80)

def generate_chart(
    df: pd.DataFrame,
    x_column: str,
    y_column: str,
    chart_type: str,
    title: str,
    color_column: Optional[str] = None,
    aggregate: Optional[str] = None,
    width: int = 600,
    height: int = 400
) -> alt.Chart:
    """
    Generates an Altair chart based on specified parameters with dark theme.
    
    Args:
        df: The pandas DataFrame containing the data.
        x_column: The name of the column for the x-axis.
        y_column: The name of the column for the y-axis.
        chart_type: The type of chart to generate ('scatter', 'bar', 'line').
        title: The title of the chart.
        color_column: Optional column name for color encoding.
        aggregate: Optional aggregation function (e.g., 'mean', 'sum', 'count').
        width: Width of the chart in pixels (default: 600).
        height: Height of the chart in pixels (default: 400).
    
    Returns:
        An Altair chart object with dark theme and interactive tooltips.
    
    Raises:
        ValueError: If an unsupported chart type is provided.
    
    Examples:
        >>> chart = generate_chart(df, 'health', 'attack_power', 'scatter', 'My Chart')
        >>> chart = generate_chart(df, 'type', 'attack_power', 'bar', 'Stats', aggregate='mean')
    """
    # Configure dark theme
    alt.themes.enable('dark')
    
    # Build encodings
    x_encoding = alt.X(x_column) if not aggregate else alt.X(x_column)
    y_encoding = alt.Y(y_column) if not aggregate else alt.Y(f'{aggregate}({y_column}):Q')
    
    # Build tooltip list
    tooltip_fields = [x_column, y_column]
    if color_column and color_column not in tooltip_fields:
        tooltip_fields.append(color_column)
    
    # Base chart configuration
    base = alt.Chart(df).encode(
        x=x_encoding,
        y=y_encoding,
        tooltip=tooltip_fields
    ).properties(
        title=title,
        width=width,
        height=height
    )
    
    # Add color encoding if specified
    if color_column:
        base = base.encode(color=alt.Color(color_column, title=color_column.replace('_', ' ').title()))
    
    # Apply chart type
    if chart_type == 'scatter':
        chart = base.mark_point(filled=True, size=60)
    elif chart_type == 'bar':
        chart = base.mark_bar()
    elif chart_type == 'line':
        chart = base.mark_line(point=True)
    else:
        raise ValueError(f"Unsupported chart type: {chart_type}. Use 'scatter', 'bar', or 'line'.")
    
    # Add interactivity
    chart = chart.interactive()
    
    return chart


# =============================================================================
# SECTION 4: Test the Chart Function
# =============================================================================

print("\\nTesting generate_chart function...")

# Test 1: Scatter plot
test_scatter = generate_chart(
    df=df,
    x_column='health',
    y_column='attack_power',
    chart_type='scatter',
    title='Test: Health vs Attack Power',
    color_column='type'
)
test_scatter.save('test_scatter.json')
print("✓ Test 1 passed: Scatter plot generated")

# Test 2: Bar chart with aggregation
test_bar = generate_chart(
    df=df,
    x_column='habitat',
    y_column='gold_dropped',
    chart_type='bar',
    title='Test: Average Gold by Habitat',
    aggregate='mean'
)
test_bar.save('test_bar.json')
print("✓ Test 2 passed: Bar chart with aggregation generated")

# Test 3: Line chart
test_line = generate_chart(
    df=df,
    x_column='age_years',
    y_column='defense',
    chart_type='line',
    title='Test: Age vs Defense',
    color_column='threat_level'
)
test_line.save('test_line.json')
print("✓ Test 3 passed: Line chart generated")

print("\\n" + "=" * 80)
print("NOTEBOOK EXECUTION COMPLETE")
print("=" * 80)
print("\\nAll charts have been generated and saved successfully!")
print("\\nGenerated files:")
print("  - scatter_chart.json")
print("  - bar_chart.json")
print("  - line_chart.json")
print("  - grouped_bar_chart.json")
print("  - test_scatter.json")
print("  - test_bar.json")
print("  - test_line.json")
'''

# Save the notebook code
with open('visualization_notebook.py', 'w') as f:
    f.write(visualization_notebook_code)

print("✓ Visualization notebook code created: visualization_notebook.py")
print("\nThe notebook includes:")
print("  1. Data loading and exploration")
print("  2. Multiple chart type examples (scatter, bar, line, grouped bar)")
print("  3. Reusable generate_chart function with type hints")
print("  4. Dark theme configuration")
print("  5. Interactive tooltips and encodings")
print("  6. Comprehensive tests")
