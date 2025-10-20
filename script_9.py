
# Create a visual guide document showing example API calls and responses
api_guide = """# API USAGE GUIDE
## Monster Data Visualization API - Quick Reference

---

## 🔑 Authentication

All API requests (except `/` and `/health`) require authentication using an API key.

**Header Format:**
```
X-API-Key: your-secret-api-key-change-in-production
```

---

## 📡 ENDPOINT REFERENCE

### 1. Root Endpoint

**Request:**
```bash
GET /
```

**Response:**
```json
{
  "message": "Monster Data Visualization API",
  "version": "1.0.0",
  "endpoints": {
    "/charts/generated": "GET - Generate a predefined scatter plot",
    "/charts/custom": "GET - Generate a custom chart with parameters",
    "/data/summary": "GET - Get data summary statistics",
    "/health": "GET - Health check endpoint"
  }
}
```

---

### 2. Health Check

**Request:**
```bash
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "message": "API is running"
}
```

---

### 3. Data Summary

**Request:**
```bash
curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
     http://localhost:8000/data/summary
```

**Response:**
```json
{
  "shape": {
    "rows": 200,
    "columns": 11
  },
  "columns": [
    "monster_id", "name", "type", "habitat", 
    "health", "attack_power", "defense", "speed",
    "threat_level", "age_years", "gold_dropped"
  ],
  "dtypes": {
    "monster_id": "int64",
    "name": "object",
    "type": "object",
    ...
  },
  "summary": {
    "health": {
      "mean": 272.915,
      "std": 124.98,
      "min": 50.0,
      "max": 499.0
    },
    ...
  }
}
```

---

### 4. Generated Chart

**Request:**
```bash
curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
     http://localhost:8000/charts/generated
```

**Response:** Vega-Lite JSON specification
```json
{
  "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
  "config": {"view": {"continuousWidth": 300, "continuousHeight": 300}},
  "data": {
    "values": [
      {"health": 351, "attack_power": 70, "type": "Orc"},
      {"health": 230, "attack_power": 60, "type": "Vampire"},
      ...
    ]
  },
  "mark": {"type": "point", "filled": true, "size": 60},
  "encoding": {
    "x": {"field": "health", "type": "quantitative"},
    "y": {"field": "attack_power", "type": "quantitative"},
    "color": {"field": "type", "type": "nominal"},
    "tooltip": [
      {"field": "name", "type": "nominal"},
      {"field": "type", "type": "nominal"},
      {"field": "health", "type": "quantitative"},
      {"field": "attack_power", "type": "quantitative"}
    ]
  },
  "title": "Monster Health vs Attack Power by Type",
  "width": 600,
  "height": 400
}
```

---

### 5. Custom Chart

**Example 1: Scatter Plot**
```bash
curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
     "http://localhost:8000/charts/custom?\\
x_column=health&\\
y_column=attack_power&\\
chart_type=scatter&\\
title=Health%20vs%20Attack&\\
color_column=type"
```

**Example 2: Bar Chart with Aggregation**
```bash
curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
     "http://localhost:8000/charts/custom?\\
x_column=habitat&\\
y_column=gold_dropped&\\
chart_type=bar&\\
aggregate=mean&\\
title=Average%20Gold%20by%20Habitat"
```

**Example 3: Line Chart**
```bash
curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
     "http://localhost:8000/charts/custom?\\
x_column=age_years&\\
y_column=defense&\\
chart_type=line&\\
title=Age%20vs%20Defense"
```

**Parameters:**
| Parameter | Required | Type | Options/Description |
|-----------|----------|------|---------------------|
| x_column | Yes | string | Column name for x-axis |
| y_column | Yes | string | Column name for y-axis |
| chart_type | Yes | string | 'scatter', 'bar', or 'line' |
| title | No | string | Chart title (default: "Custom Chart") |
| color_column | No | string | Column for color encoding |
| aggregate | No | string | 'mean', 'sum', or 'count' |
| width | No | integer | Chart width in pixels (default: 600) |
| height | No | integer | Chart height in pixels (default: 400) |

---

## 🚨 ERROR RESPONSES

### 400 Bad Request
Invalid parameters or chart type
```json
{
  "detail": "Unsupported chart type: pie"
}
```

### 403 Forbidden
Invalid or missing API key
```json
{
  "detail": "Invalid API key"
}
```

### 404 Not Found
Data file not found
```json
{
  "detail": "Data file not found at monster_data.csv"
}
```

### 500 Internal Server Error
Server-side error
```json
{
  "detail": "Error generating chart: <error details>"
}
```

---

## 🔧 PYTHON USAGE EXAMPLES

### Example 1: Simple Request
```python
import requests
import json

url = "http://localhost:8000/charts/generated"
headers = {"X-API-Key": "your-secret-api-key-change-in-production"}

response = requests.get(url, headers=headers)
chart_spec = response.json()

# Save to file
with open('chart.json', 'w') as f:
    json.dump(chart_spec, f, indent=2)
```

### Example 2: Custom Chart Request
```python
import requests

url = "http://localhost:8000/charts/custom"
headers = {"X-API-Key": "your-secret-api-key-change-in-production"}
params = {
    "x_column": "health",
    "y_column": "attack_power",
    "chart_type": "scatter",
    "title": "Custom Scatter Plot",
    "color_column": "type"
}

response = requests.get(url, headers=headers, params=params)

if response.status_code == 200:
    chart_spec = response.json()
    print("Chart generated successfully!")
else:
    print(f"Error: {response.status_code}")
    print(response.json())
```

### Example 3: Rendering with Altair
```python
import requests
import altair as alt

url = "http://localhost:8000/charts/generated"
headers = {"X-API-Key": "your-secret-api-key-change-in-production"}

response = requests.get(url, headers=headers)
chart_spec = response.json()

# Create Altair chart from specification
chart = alt.Chart.from_dict(chart_spec)

# Display in Jupyter notebook
chart

# Or save as HTML
chart.save('chart.html')

# Or save as PNG (requires altair_saver)
chart.save('chart.png')
```

---

## 🌐 JAVASCRIPT USAGE EXAMPLE

```javascript
// Fetch chart and render with Vega-Embed
async function fetchAndRenderChart() {
  const response = await fetch('http://localhost:8000/charts/generated', {
    headers: {
      'X-API-Key': 'your-secret-api-key-change-in-production'
    }
  });
  
  const chartSpec = await response.json();
  
  // Render with Vega-Embed
  vegaEmbed('#vis', chartSpec);
}

fetchAndRenderChart();
```

```html
<!DOCTYPE html>
<html>
<head>
  <script src="https://cdn.jsdelivr.net/npm/vega@5"></script>
  <script src="https://cdn.jsdelivr.net/npm/vega-lite@5"></script>
  <script src="https://cdn.jsdelivr.net/npm/vega-embed@6"></script>
</head>
<body>
  <div id="vis"></div>
  <script src="app.js"></script>
</body>
</html>
```

---

## 📊 AVAILABLE DATA COLUMNS

| Column | Type | Range | Description |
|--------|------|-------|-------------|
| monster_id | Numeric | 1-200 | Unique identifier |
| name | Text | - | Monster name |
| type | Categorical | 7 types | Dragon, Goblin, Troll, Vampire, Werewolf, Zombie, Orc |
| habitat | Categorical | 6 habitats | Mountain, Forest, Cave, Swamp, Castle, Desert |
| health | Numeric | 50-500 | Health points |
| attack_power | Numeric | 10-100 | Attack strength |
| defense | Numeric | 5-80 | Defense rating |
| speed | Numeric | 20-120 | Movement speed |
| threat_level | Categorical | 4 levels | Low, Medium, High, Critical |
| age_years | Numeric | 1-1000 | Age in years |
| gold_dropped | Numeric | 0-1000 | Gold reward |

---

## 💡 TIPS & BEST PRACTICES

1. **Always include the API key** in the X-API-Key header
2. **URL encode** special characters in query parameters
3. **Check response status** before processing JSON
4. **Handle errors gracefully** with try-except blocks
5. **Cache responses** when appropriate to reduce server load
6. **Use meaningful chart titles** for better visualization context
7. **Choose appropriate chart types** based on data:
   - Scatter: Relationship between two numeric variables
   - Bar: Comparison of categories or aggregated values
   - Line: Trends over continuous variables

---

## 🔄 WORKFLOW EXAMPLE

```
1. Start server → python api_app.py
2. Check health → curl http://localhost:8000/health
3. Get data summary → Request with API key
4. Generate charts → Request with appropriate parameters
5. Render in application → Use Vega-Lite or Altair
6. Test changes → python test_api.py
```

---

**Last Updated:** October 2025
**API Version:** 1.0.0
"""

with open('API_USAGE_GUIDE.md', 'w') as f:
    f.write(api_guide)

print("✓ API usage guide created: API_USAGE_GUIDE.md")
print("\nThe guide includes:")
print("  1. Authentication details")
print("  2. All endpoint examples")
print("  3. Request/response formats")
print("  4. Error handling")
print("  5. Python usage examples")
print("  6. JavaScript/HTML examples")
print("  7. Data column reference")
print("  8. Best practices")
