
# Create the FastAPI application code
fastapi_app_code = '''"""
FastAPI Application with Altair Visualization Endpoint
=======================================================
This module implements a FastAPI application with visualization endpoints
that generate Altair charts and return them as JSON specifications.
"""

from fastapi import FastAPI, HTTPException, Depends, Security
from fastapi.security import APIKeyHeader
from fastapi.responses import JSONResponse
from typing import Optional
import pandas as pd
import altair as alt
import json
import os
from enum import Enum

# =============================================================================
# Configuration
# =============================================================================

# API Key configuration
API_KEY = "your-secret-api-key-change-in-production"
API_KEY_NAME = "X-API-Key"
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=True)

# Data file path
DATA_FILE_PATH = 'monster_data.csv'

# =============================================================================
# Chart Types Enum
# =============================================================================

class ChartType(str, Enum):
    """Supported chart types."""
    scatter = "scatter"
    bar = "bar"
    line = "line"

# =============================================================================
# FastAPI Application
# =============================================================================

app = FastAPI(
    title="Monster Data Visualization API",
    description="API for generating interactive Altair visualizations from monster data",
    version="1.0.0"
)

# =============================================================================
# Security Dependencies
# =============================================================================

async def verify_api_key(api_key: str = Security(api_key_header)) -> str:
    """
    Verify the API key from the request header.
    
    Args:
        api_key: The API key from the X-API-Key header.
    
    Returns:
        The validated API key.
    
    Raises:
        HTTPException: If the API key is invalid.
    """
    if api_key != API_KEY:
        raise HTTPException(
            status_code=403,
            detail="Invalid API key"
        )
    return api_key

# =============================================================================
# Chart Generation Function
# =============================================================================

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
        width: Width of the chart in pixels.
        height: Height of the chart in pixels.
    
    Returns:
        An Altair chart object with dark theme and interactive tooltips.
    
    Raises:
        ValueError: If an unsupported chart type is provided.
    """
    # Configure dark theme
    alt.themes.enable('dark')
    
    # Build encodings
    x_encoding = alt.X(x_column)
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
        raise ValueError(f"Unsupported chart type: {chart_type}")
    
    # Add interactivity
    chart = chart.interactive()
    
    return chart

# =============================================================================
# Helper Functions
# =============================================================================

def load_monster_data() -> pd.DataFrame:
    """
    Load the monster data from CSV file.
    
    Returns:
        DataFrame containing monster data.
    
    Raises:
        HTTPException: If the data file is not found.
    """
    try:
        df = pd.read_csv(DATA_FILE_PATH)
        return df
    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail=f"Data file not found at {DATA_FILE_PATH}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error loading data: {str(e)}"
        )

# =============================================================================
# API Endpoints
# =============================================================================

@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Monster Data Visualization API",
        "version": "1.0.0",
        "endpoints": {
            "/charts/generated": "GET - Generate a predefined scatter plot",
            "/charts/custom": "GET - Generate a custom chart with parameters",
            "/data/summary": "GET - Get data summary statistics",
            "/health": "GET - Health check endpoint"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "message": "API is running"}

@app.get("/data/summary")
async def get_data_summary(api_key: str = Depends(verify_api_key)):
    """
    Get summary statistics of the monster data.
    
    Returns:
        JSON with data summary including shape, columns, and basic statistics.
    """
    df = load_monster_data()
    
    return {
        "shape": {
            "rows": len(df),
            "columns": len(df.columns)
        },
        "columns": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "summary": df.describe().to_dict(),
        "missing_values": df.isnull().sum().to_dict()
    }

@app.get("/charts/generated")
async def get_generated_chart(api_key: str = Depends(verify_api_key)):
    """
    Generate a predefined scatter plot visualization.
    
    Returns:
        JSON containing the Vega-Lite specification for the chart.
    
    Example:
        curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
             http://localhost:8000/charts/generated
    """
    # Load the dataset
    df = load_monster_data()
    
    try:
        # Generate scatter plot: Health vs Attack Power
        chart = generate_chart(
            df=df,
            x_column='health',
            y_column='attack_power',
            chart_type='scatter',
            title='Monster Health vs Attack Power by Type',
            color_column='type'
        )
        
        # Convert to JSON
        chart_json = chart.to_json()
        
        # Return as JSON response
        return JSONResponse(content=json.loads(chart_json))
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating chart: {e}")

@app.get("/charts/custom")
async def get_custom_chart(
    x_column: str,
    y_column: str,
    chart_type: ChartType,
    title: str = "Custom Chart",
    color_column: Optional[str] = None,
    aggregate: Optional[str] = None,
    width: int = 600,
    height: int = 400,
    api_key: str = Depends(verify_api_key)
):
    """
    Generate a custom chart based on query parameters.
    
    Args:
        x_column: Column name for x-axis.
        y_column: Column name for y-axis.
        chart_type: Type of chart ('scatter', 'bar', or 'line').
        title: Chart title (optional).
        color_column: Column name for color encoding (optional).
        aggregate: Aggregation function like 'mean', 'sum', 'count' (optional).
        width: Chart width in pixels (default: 600).
        height: Chart height in pixels (default: 400).
    
    Returns:
        JSON containing the Vega-Lite specification for the custom chart.
    
    Example:
        curl -H "X-API-Key: your-secret-api-key-change-in-production" \\
             "http://localhost:8000/charts/custom?x_column=health&y_column=attack_power&chart_type=scatter&color_column=type"
    """
    # Load the dataset
    df = load_monster_data()
    
    # Validate columns exist
    if x_column not in df.columns:
        raise HTTPException(status_code=400, detail=f"Column '{x_column}' not found in dataset")
    if y_column not in df.columns:
        raise HTTPException(status_code=400, detail=f"Column '{y_column}' not found in dataset")
    if color_column and color_column not in df.columns:
        raise HTTPException(status_code=400, detail=f"Column '{color_column}' not found in dataset")
    
    try:
        # Generate the custom chart
        chart = generate_chart(
            df=df,
            x_column=x_column,
            y_column=y_column,
            chart_type=chart_type.value,
            title=title,
            color_column=color_column,
            aggregate=aggregate,
            width=width,
            height=height
        )
        
        # Convert to JSON
        chart_json = chart.to_json()
        
        # Return as JSON response
        return JSONResponse(content=json.loads(chart_json))
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating chart: {e}")

# =============================================================================
# Application Startup
# =============================================================================

if __name__ == "__main__":
    import uvicorn
    print("Starting Monster Data Visualization API...")
    print("API Documentation available at: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
'''

# Save the FastAPI application code
with open('api_app.py', 'w') as f:
    f.write(fastapi_app_code)

print("✓ FastAPI application created: api_app.py")
print("\nThe API includes:")
print("  1. API key authentication (X-API-Key header)")
print("  2. /charts/generated endpoint - predefined scatter plot")
print("  3. /charts/custom endpoint - custom chart with parameters")
print("  4. /data/summary endpoint - data statistics")
print("  5. /health endpoint - health check")
print("  6. Error handling with HTTPException")
print("  7. Type hints and comprehensive documentation")
print("  8. Interactive API docs at /docs")
