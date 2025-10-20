import plotly.graph_objects as go
import plotly.express as px
import numpy as np

# Create figure
fig = go.Figure()

# Define positions for flowchart elements
positions = {
    'user_client': (0.5, 0.9),
    'http_request': (0.5, 0.8),
    'fastapi': (0.5, 0.7),
    'decision': (0.5, 0.6),
    'error': (0.2, 0.5),
    'load_data': (0.5, 0.5),
    'generate_chart': (0.5, 0.4),
    'altair': (0.5, 0.3),
    'vega_lite': (0.5, 0.2),
    'http_response': (0.5, 0.1)
}

# Colors for different element types
colors = {
    'process': '#1FB8CD',  # Strong cyan for processes
    'io': '#2E8B57',       # Sea green for input/output
    'decision': '#D2BA4C', # Moderate yellow for decision
    'error': '#DB4545'     # Bright red for error
}

# Helper function to create rectangle
def create_rect(x, y, width, height, color, text):
    fig.add_shape(
        type="rect",
        x0=x-width/2, y0=y-height/2,
        x1=x+width/2, y1=y+height/2,
        fillcolor=color,
        line=dict(color="black", width=2)
    )
    fig.add_annotation(
        x=x, y=y,
        text=text,
        showarrow=False,
        font=dict(size=10, color="black"),
        bgcolor="rgba(255,255,255,0)",
        bordercolor="rgba(255,255,255,0)"
    )

# Helper function to create parallelogram (input/output)
def create_parallelogram(x, y, width, height, color, text):
    fig.add_shape(
        type="path",
        path=f"M {x-width/2+0.02},{y-height/2} L {x+width/2},{y-height/2} L {x+width/2-0.02},{y+height/2} L {x-width/2},{y+height/2} Z",
        fillcolor=color,
        line=dict(color="black", width=2)
    )
    fig.add_annotation(
        x=x, y=y,
        text=text,
        showarrow=False,
        font=dict(size=10, color="black"),
        bgcolor="rgba(255,255,255,0)",
        bordercolor="rgba(255,255,255,0)"
    )

# Helper function to create diamond
def create_diamond(x, y, width, height, color, text):
    fig.add_shape(
        type="path",
        path=f"M {x},{y+height/2} L {x+width/2},{y} L {x},{y-height/2} L {x-width/2},{y} Z",
        fillcolor=color,
        line=dict(color="black", width=2)
    )
    fig.add_annotation(
        x=x, y=y,
        text=text,
        showarrow=False,
        font=dict(size=9, color="black"),
        bgcolor="rgba(255,255,255,0)",
        bordercolor="rgba(255,255,255,0)"
    )

# Helper function to create arrow
def create_arrow(x1, y1, x2, y2, text=""):
    fig.add_annotation(
        x=x2, y=y2,
        ax=x1, ay=y1,
        xref='x', yref='y',
        axref='x', ayref='y',
        arrowhead=2,
        arrowsize=1,
        arrowwidth=2,
        arrowcolor="black",
        text=text,
        font=dict(size=9),
        bgcolor="white" if text else "rgba(255,255,255,0)"
    )

# Create flowchart elements
create_rect(positions['user_client'][0], positions['user_client'][1], 0.15, 0.06, colors['process'], "User/Client")

create_parallelogram(positions['http_request'][0], positions['http_request'][1], 0.2, 0.06, colors['io'], "HTTP Request<br>with API Key")

create_rect(positions['fastapi'][0], positions['fastapi'][1], 0.2, 0.06, colors['process'], "FastAPI App<br>api_app.py")

create_diamond(positions['decision'][0], positions['decision'][1], 0.15, 0.08, colors['decision'], "Valid<br>API Key?")

create_parallelogram(positions['error'][0], positions['error'][1], 0.15, 0.06, colors['error'], "403 Forbidden<br>Error")

create_rect(positions['load_data'][0], positions['load_data'][1], 0.2, 0.06, colors['process'], "Load Data<br>monster_data.csv")

create_rect(positions['generate_chart'][0], positions['generate_chart'][1], 0.2, 0.06, colors['process'], "Generate Chart<br>Function")

create_rect(positions['altair'][0], positions['altair'][1], 0.2, 0.06, colors['process'], "Altair Viz<br>Engine")

create_rect(positions['vega_lite'][0], positions['vega_lite'][1], 0.2, 0.06, colors['process'], "Vega-Lite JSON<br>Specification")

create_parallelogram(positions['http_response'][0], positions['http_response'][1], 0.18, 0.06, colors['io'], "HTTP Response<br>JSON")

# Create arrows
create_arrow(positions['user_client'][0], positions['user_client'][1]-0.03, 
            positions['http_request'][0], positions['http_request'][1]+0.03)

create_arrow(positions['http_request'][0], positions['http_request'][1]-0.03, 
            positions['fastapi'][0], positions['fastapi'][1]+0.03)

create_arrow(positions['fastapi'][0], positions['fastapi'][1]-0.03, 
            positions['decision'][0], positions['decision'][1]+0.04)

create_arrow(positions['decision'][0]-0.075, positions['decision'][1]-0.02, 
            positions['error'][0]+0.075, positions['error'][1]+0.02, "No")

create_arrow(positions['decision'][0], positions['decision'][1]-0.04, 
            positions['load_data'][0], positions['load_data'][1]+0.03, "Yes")

create_arrow(positions['load_data'][0], positions['load_data'][1]-0.03, 
            positions['generate_chart'][0], positions['generate_chart'][1]+0.03)

create_arrow(positions['generate_chart'][0], positions['generate_chart'][1]-0.03, 
            positions['altair'][0], positions['altair'][1]+0.03)

create_arrow(positions['altair'][0], positions['altair'][1]-0.03, 
            positions['vega_lite'][0], positions['vega_lite'][1]+0.03)

create_arrow(positions['vega_lite'][0], positions['vega_lite'][1]-0.03, 
            positions['http_response'][0], positions['http_response'][1]+0.03)

# Arrow from response back to user
create_arrow(positions['http_response'][0]-0.09, positions['http_response'][1], 
            positions['user_client'][0]-0.075, positions['user_client'][1])

# Arrow from error back to user
create_arrow(positions['error'][0]-0.075, positions['error'][1]-0.03, 
            positions['user_client'][0]-0.075, positions['user_client'][1]+0.03)

# Set layout
fig.update_layout(
    title="Monster Data Viz Architecture",
    xaxis=dict(range=[0, 1], showgrid=False, showticklabels=False, zeroline=False),
    yaxis=dict(range=[0, 1], showgrid=False, showticklabels=False, zeroline=False),
    showlegend=False,
    plot_bgcolor='white',
    paper_bgcolor='white'
)

# Save the chart
fig.write_image("architecture_chart.png")
fig.write_image("architecture_chart.svg", format="svg")

print("Architecture flowchart saved as architecture_chart.png and architecture_chart.svg")