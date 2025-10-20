
# Create requirements.txt file
requirements = """# Requirements for Monster Data Visualization Project
# ====================================================

# Core Dependencies
pandas>=2.0.0
altair>=5.0.0
numpy>=1.24.0

# FastAPI and Server
fastapi>=0.100.0
uvicorn[standard]>=0.23.0

# Additional Dependencies
python-multipart>=0.0.6
requests>=2.31.0

# Optional: For Jupyter Notebook support
jupyter>=1.0.0
notebook>=7.0.0

# Optional: For testing
pytest>=7.4.0
httpx>=0.24.0
"""

with open('requirements.txt', 'w') as f:
    f.write(requirements)

print("✓ Requirements file created: requirements.txt")
