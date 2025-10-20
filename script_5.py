
# Create a comprehensive README
readme_content = """# Monster Data Visualization Lab Project

A complete implementation of an Altair visualization system integrated with FastAPI, featuring interactive charts, API authentication, and comprehensive testing.

## 📋 Project Overview

This project demonstrates:
- **Data Exploration**: Loading and analyzing monster statistics data
- **Altair Visualizations**: Creating interactive charts (scatter, bar, line)
- **Reusable Functions**: Type-hinted chart generation function
- **FastAPI Integration**: RESTful API endpoints for visualization
- **API Security**: API key authentication
- **Comprehensive Testing**: Automated endpoint testing

## 🗂️ Project Structure

```
monster-visualization-project/
├── monster_data.csv           # Monster statistics dataset (200 records)
├── visualization_notebook.py  # Data exploration and chart examples
├── api_app.py                 # FastAPI application with endpoints
├── test_api.py                # Automated API testing script
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 📊 Dataset Information

The `monster_data.csv` file contains 200 monster records with the following attributes:

| Column         | Type    | Description                           |
|----------------|---------|---------------------------------------|
| monster_id     | int64   | Unique identifier                     |
| name           | object  | Monster name                          |
| type           | object  | Monster type (Dragon, Goblin, etc.)   |
| habitat        | object  | Living environment                    |
| health         | int64   | Health points (50-500)                |
| attack_power   | int64   | Attack strength (10-100)              |
| defense        | int64   | Defense rating (5-80)                 |
| speed          | int64   | Movement speed (20-120)               |
| threat_level   | object  | Threat classification                 |
| age_years      | int64   | Age in years (1-1000)                 |
| gold_dropped   | int64   | Gold reward (0-1000)                  |

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Steps

1. **Clone or download the project files**

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Verify installation:**
```bash
python -c "import pandas, altair, fastapi; print('All dependencies installed!')"
```

## 💻 Usage

### 1. Data Exploration and Visualization

Run the visualization notebook to explore the data and create charts:

```bash
python visualization_notebook.py
```

This will:
- Load and display monster data statistics
- Create 4 different chart types (scatter, bar, line, grouped bar)
- Test the `generate_chart()` function
- Save chart specifications as JSON files

**Generated files:**
- `scatter_chart.json`
- `bar_chart.json`
- `line_chart.json`
- `grouped_bar_chart.json`
- `test_scatter.json`
- `test_bar.json`
- `test_line.json`

### 2. Start the FastAPI Server

Launch the API server:

```bash
python api_app.py
```

The server will start at `http://localhost:8000`

**Access interactive documentation:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 3. Test the API Endpoints

In a new terminal, run the test script:

```bash
python test_api.py
```

This will test all endpoints and display results.

## 🔌 API Endpoints

### Authentication

All endpoints (except `/` and `/health`) require an API key in the header:

```bash
X-API-Key: your-secret-api-key-change-in-production
```

### Available Endpoints

#### 1. Root Endpoint
```bash
GET /
```
Returns API information and available endpoints.

**Example:**
```bash
curl http://localhost:8000/
```

#### 2. Health Check
```bash
GET /health
```
Returns server health status.

**Example:**
```bash
curl http://localhost:8000/health
```

#### 3. Data Summary
```bash
GET /data/summary
```
Returns dataset statistics and information.

**Example:**
```bash
curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
     http://localhost:8000/data/summary
```

#### 4. Generated Chart
```bash
GET /charts/generated
```
Returns a predefined scatter plot (Health vs Attack Power).

**Example:**
```bash
curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
     http://localhost:8000/charts/generated
```

**Response:** Vega-Lite JSON specification

#### 5. Custom Chart
```bash
GET /charts/custom
```

Create custom charts with query parameters.

**Parameters:**
- `x_column` (required): Column for x-axis
- `y_column` (required): Column for y-axis
- `chart_type` (required): `scatter`, `bar`, or `line`
- `title` (optional): Chart title (default: "Custom Chart")
- `color_column` (optional): Column for color encoding
- `aggregate` (optional): Aggregation function (`mean`, `sum`, `count`)
- `width` (optional): Chart width in pixels (default: 600)
- `height` (optional): Chart height in pixels (default: 400)

**Examples:**

Scatter plot with color:
```bash
curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
     "http://localhost:8000/charts/custom?x_column=health&y_column=attack_power&chart_type=scatter&color_column=type&title=Health%20vs%20Attack"
```

Bar chart with aggregation:
```bash
curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
     "http://localhost:8000/charts/custom?x_column=habitat&y_column=gold_dropped&chart_type=bar&aggregate=mean&title=Average%20Gold%20by%20Habitat"
```

Line chart:
```bash
curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
     "http://localhost:8000/charts/custom?x_column=age_years&y_column=defense&chart_type=line&title=Age%20vs%20Defense"
```

## 🎨 Chart Generation Function

The core `generate_chart()` function provides a reusable interface for creating Altair charts:

```python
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
    \"\"\"
    Generates an Altair chart with dark theme and interactive tooltips.
    
    Args:
        df: DataFrame containing the data
        x_column: Column for x-axis
        y_column: Column for y-axis
        chart_type: 'scatter', 'bar', or 'line'
        title: Chart title
        color_column: Optional column for color encoding
        aggregate: Optional aggregation ('mean', 'sum', 'count')
        width: Chart width in pixels
        height: Chart height in pixels
    
    Returns:
        Interactive Altair chart object
    \"\"\"
```

**Features:**
- Dark theme enabled
- Interactive tooltips
- Support for color encoding
- Aggregation support
- Type hints for all parameters
- Error handling for invalid chart types

## 🧪 Testing

### Manual Testing with cURL

Test the generated chart endpoint:
```bash
curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
     http://localhost:8000/charts/generated | jq '.'
```

Test with invalid API key (should return 403):
```bash
curl -H "X-API-Key: invalid-key" \\
     http://localhost:8000/charts/generated
```

### Automated Testing

Run the test script:
```bash
python test_api.py
```

The script tests:
- All 7 endpoints
- Vega-Lite specification validation
- Authentication with valid/invalid keys
- Error handling
- Response content validation

## 📝 Implementation Details

### Dark Theme Configuration
All charts use Altair's dark theme:
```python
alt.themes.enable('dark')
```

### Interactive Features
Charts include:
- Pan and zoom capabilities
- Hover tooltips with data details
- Dynamic encoding based on parameters

### Security
- API key authentication via header
- FastAPI dependency injection for auth
- HTTPException for error responses
- Input validation for all parameters

### Error Handling
The API provides detailed error messages:
- 400: Bad Request (invalid parameters)
- 403: Forbidden (invalid API key)
- 404: Not Found (missing data file)
- 500: Internal Server Error

## 🔧 Customization

### Change API Key
Edit `API_KEY` in `api_app.py` and `test_api.py`:
```python
API_KEY = "your-new-secret-key"
```

### Change Data File Path
Edit `DATA_FILE_PATH` in `api_app.py`:
```python
DATA_FILE_PATH = 'path/to/your/data.csv'
```

### Add New Chart Types
Extend the `generate_chart()` function:
```python
elif chart_type == 'area':
    chart = base.mark_area()
```

### Modify Theme
Change the Altair theme:
```python
alt.themes.enable('ggplot2')  # or 'quartz', 'vox', etc.
```

## 📚 Key Concepts Demonstrated

1. **Data Analysis**: Using pandas for data loading and exploration
2. **Declarative Visualization**: Altair's grammar of graphics approach
3. **RESTful API Design**: FastAPI endpoints following REST principles
4. **API Security**: Authentication using API keys
5. **Type Hints**: Python type annotations for better code quality
6. **Error Handling**: Comprehensive exception handling
7. **Testing**: Automated endpoint testing
8. **Documentation**: Interactive API docs with FastAPI

## 🎯 Learning Outcomes

By completing this lab, you have learned to:
- Load and explore data with pandas
- Create multiple chart types with Altair
- Implement reusable visualization functions
- Build a RESTful API with FastAPI
- Integrate visualizations with web APIs
- Implement API authentication
- Test API endpoints programmatically
- Generate Vega-Lite JSON specifications

## 🐛 Troubleshooting

### Server won't start
- Check if port 8000 is already in use
- Try a different port: `uvicorn.run(app, host="0.0.0.0", port=8001)`

### Tests fail with connection error
- Ensure the FastAPI server is running
- Verify the server is on localhost:8000
- Check firewall settings

### Charts not rendering
- Verify data file exists
- Check column names match dataset
- Ensure all required parameters are provided

### Authentication fails
- Verify API key matches in both files
- Check header name is exactly "X-API-Key"
- Ensure no extra spaces in the key

## 📖 Additional Resources

- [Altair Documentation](https://altair-viz.github.io/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Vega-Lite Specification](https://vega.github.io/vega-lite/)
- [Pandas Documentation](https://pandas.pydata.org/)

## ✅ Project Checklist

- [x] Create notebook for visualization exploration
- [x] Load and explore monster data
- [x] Experiment with different chart types (scatter, bar, line)
- [x] Implement chart function with proper typing
- [x] Configure dark theme
- [x] Add interactive tooltips and encodings
- [x] Integrate visualization with FastAPI
- [x] Create multiple API endpoints
- [x] Implement API key authentication
- [x] Test chart rendering
- [x] Create comprehensive documentation

## 🎉 Conclusion

This project successfully demonstrates a complete data visualization pipeline from exploration to production-ready API deployment. The modular design allows for easy extension and customization for different datasets and visualization requirements.

---

**Project Status:** ✅ Complete

**Author:** Lab Project Implementation

**Date:** October 2025
"""

with open('README.md', 'w') as f:
    f.write(readme_content)

print("✓ README documentation created: README.md")
print("\nThe README includes:")
print("  1. Complete project overview")
print("  2. Dataset information table")
print("  3. Installation instructions")
print("  4. Comprehensive usage guide")
print("  5. API endpoint documentation with examples")
print("  6. Testing instructions")
print("  7. Troubleshooting section")
print("  8. Customization guide")
