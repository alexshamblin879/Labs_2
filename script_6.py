
# Create a setup script for easy installation
setup_script = """#!/usr/bin/env python3
\"\"\"
Setup Script for Monster Data Visualization Project
====================================================
This script automates the project setup process.
\"\"\"

import os
import sys
import subprocess

def print_header(text):
    print("\\n" + "=" * 80)
    print(text)
    print("=" * 80)

def check_python_version():
    \"\"\"Check if Python version is 3.8 or higher.\"\"\"
    print_header("Checking Python Version")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("✗ Python 3.8 or higher is required!")
        return False
    
    print("✓ Python version is compatible")
    return True

def install_dependencies():
    \"\"\"Install required packages from requirements.txt.\"\"\"
    print_header("Installing Dependencies")
    
    if not os.path.exists('requirements.txt'):
        print("✗ requirements.txt not found!")
        return False
    
    try:
        print("Installing packages...")
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✓ All dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing dependencies: {e}")
        return False

def verify_files():
    \"\"\"Verify all required files exist.\"\"\"
    print_header("Verifying Project Files")
    
    required_files = [
        'monster_data.csv',
        'visualization_notebook.py',
        'api_app.py',
        'test_api.py',
        'requirements.txt',
        'README.md'
    ]
    
    all_present = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} - MISSING")
            all_present = False
    
    return all_present

def test_imports():
    \"\"\"Test if all required packages can be imported.\"\"\"
    print_header("Testing Package Imports")
    
    packages = {
        'pandas': 'pandas',
        'altair': 'altair',
        'numpy': 'numpy',
        'fastapi': 'fastapi',
        'uvicorn': 'uvicorn',
        'requests': 'requests'
    }
    
    all_imported = True
    for name, import_name in packages.items():
        try:
            __import__(import_name)
            print(f"✓ {name}")
        except ImportError:
            print(f"✗ {name} - FAILED TO IMPORT")
            all_imported = False
    
    return all_imported

def display_next_steps():
    \"\"\"Display next steps for the user.\"\"\"
    print_header("Setup Complete! Next Steps")
    
    print(\"\"\"
1. Explore the data and create visualizations:
   python visualization_notebook.py

2. Start the FastAPI server:
   python api_app.py

3. In a new terminal, test the API:
   python test_api.py

4. Access interactive API documentation:
   http://localhost:8000/docs

5. Read the README.md for detailed documentation

Happy coding! 🚀
    \"\"\")

def main():
    \"\"\"Main setup function.\"\"\"
    print_header("Monster Data Visualization Project Setup")
    print("This script will set up the project environment.\\n")
    
    # Step 1: Check Python version
    if not check_python_version():
        print("\\n⚠ Please upgrade Python and try again.")
        sys.exit(1)
    
    # Step 2: Verify files
    if not verify_files():
        print("\\n⚠ Some project files are missing. Please ensure all files are present.")
        response = input("\\nContinue anyway? (y/n): ")
        if response.lower() != 'y':
            sys.exit(1)
    
    # Step 3: Install dependencies
    print("\\nReady to install dependencies.")
    response = input("Continue? (y/n): ")
    if response.lower() != 'y':
        print("Setup cancelled.")
        sys.exit(0)
    
    if not install_dependencies():
        print("\\n⚠ Dependency installation failed. Please install manually:")
        print("  pip install -r requirements.txt")
        sys.exit(1)
    
    # Step 4: Test imports
    if not test_imports():
        print("\\n⚠ Some packages failed to import. Please check installation.")
        sys.exit(1)
    
    # Step 5: Display next steps
    display_next_steps()

if __name__ == "__main__":
    main()
"""

with open('setup.py', 'w') as f:
    f.write(setup_script)

# Make it executable on Unix systems
try:
    os.chmod('setup.py', 0o755)
except:
    pass

print("✓ Setup script created: setup.py")
print("\nThe setup script includes:")
print("  1. Python version check (3.8+)")
print("  2. File verification")
print("  3. Automated dependency installation")
print("  4. Import testing")
print("  5. Next steps guidance")
