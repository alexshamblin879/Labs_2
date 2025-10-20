
# Create the testing script
test_script_code = '''"""
API Testing Script
==================
This script tests the FastAPI visualization endpoints.
"""

import requests
import json
from typing import Dict, Any

# Configuration
API_BASE_URL = "http://localhost:8000"
API_KEY = "your-secret-api-key-change-in-production"

# Headers with API key
headers = {
    "X-API-Key": API_KEY
}

def print_section(title: str):
    """Print a formatted section header."""
    print("\\n" + "=" * 80)
    print(title)
    print("=" * 80)

def test_endpoint(endpoint: str, description: str, params: Dict[str, Any] = None) -> bool:
    """
    Test a single API endpoint.
    
    Args:
        endpoint: The endpoint path.
        description: Description of what is being tested.
        params: Optional query parameters.
    
    Returns:
        True if test passed, False otherwise.
    """
    print(f"\\nTesting: {description}")
    print(f"Endpoint: {endpoint}")
    
    url = f"{API_BASE_URL}{endpoint}"
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            print("✓ Test PASSED")
            
            # Check response content
            content_type = response.headers.get('Content-Type', '')
            print(f"Content-Type: {content_type}")
            
            if 'application/json' in content_type:
                data = response.json()
                
                # For chart endpoints, validate Vega-Lite structure
                if '/charts/' in endpoint:
                    required_keys = ['data', 'mark', 'encoding']
                    has_keys = all(key in data for key in required_keys)
                    if has_keys:
                        print("✓ Valid Vega-Lite specification")
                        print(f"  - Mark type: {data.get('mark', {})}")
                        print(f"  - Encodings: {list(data.get('encoding', {}).keys())}")
                        print(f"  - Title: {data.get('title', 'N/A')}")
                    else:
                        print("⚠ Response does not contain expected Vega-Lite keys")
                        print(f"  Keys found: {list(data.keys())}")
                
                # Print first 200 characters of response
                response_preview = json.dumps(data, indent=2)[:200]
                print(f"\\nResponse preview:\\n{response_preview}...")
                
            return True
        else:
            print(f"✗ Test FAILED - Status: {response.status_code}")
            print(f"Error: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("✗ Test FAILED - Connection Error")
        print("⚠ Make sure the FastAPI server is running on localhost:8000")
        print("  Run: python api_app.py")
        return False
    except requests.exceptions.Timeout:
        print("✗ Test FAILED - Request Timeout")
        return False
    except Exception as e:
        print(f"✗ Test FAILED - Exception: {e}")
        return False

def main():
    """Run all API tests."""
    print_section("FASTAPI VISUALIZATION API TEST SUITE")
    
    tests = [
        {
            "endpoint": "/",
            "description": "Root endpoint - API information",
            "params": None
        },
        {
            "endpoint": "/health",
            "description": "Health check endpoint",
            "params": None
        },
        {
            "endpoint": "/data/summary",
            "description": "Data summary endpoint",
            "params": None
        },
        {
            "endpoint": "/charts/generated",
            "description": "Generated chart endpoint (scatter plot)",
            "params": None
        },
        {
            "endpoint": "/charts/custom",
            "description": "Custom scatter chart",
            "params": {
                "x_column": "health",
                "y_column": "attack_power",
                "chart_type": "scatter",
                "title": "Custom Scatter: Health vs Attack",
                "color_column": "type"
            }
        },
        {
            "endpoint": "/charts/custom",
            "description": "Custom bar chart with aggregation",
            "params": {
                "x_column": "habitat",
                "y_column": "gold_dropped",
                "chart_type": "bar",
                "title": "Average Gold by Habitat",
                "aggregate": "mean"
            }
        },
        {
            "endpoint": "/charts/custom",
            "description": "Custom line chart",
            "params": {
                "x_column": "age_years",
                "y_column": "defense",
                "chart_type": "line",
                "title": "Age vs Defense"
            }
        }
    ]
    
    # Run all tests
    results = []
    for test in tests:
        result = test_endpoint(
            endpoint=test["endpoint"],
            description=test["description"],
            params=test.get("params")
        )
        results.append(result)
    
    # Print summary
    print_section("TEST SUMMARY")
    passed = sum(results)
    total = len(results)
    print(f"\\nTests Passed: {passed}/{total}")
    print(f"Success Rate: {(passed/total)*100:.1f}%")
    
    if passed == total:
        print("\\n✓ All tests passed successfully!")
    else:
        print(f"\\n⚠ {total - passed} test(s) failed")
    
    # Test authentication
    print_section("TESTING AUTHENTICATION")
    print("\\nTesting with invalid API key...")
    
    invalid_headers = {"X-API-Key": "invalid-key"}
    try:
        response = requests.get(f"{API_BASE_URL}/charts/generated", headers=invalid_headers)
        if response.status_code == 403:
            print("✓ Authentication working - Invalid key rejected")
        else:
            print(f"⚠ Unexpected status code: {response.status_code}")
    except Exception as e:
        print(f"✗ Error testing authentication: {e}")
    
    print("\\n" + "=" * 80)
    print("TESTING COMPLETE")
    print("=" * 80)

if __name__ == "__main__":
    main()
'''

# Save the test script
with open('test_api.py', 'w') as f:
    f.write(test_script_code)

print("✓ API test script created: test_api.py")
print("\nThe test script includes:")
print("  1. Automated testing of all endpoints")
print("  2. Vega-Lite specification validation")
print("  3. Authentication testing")
print("  4. Error handling")
print("  5. Comprehensive test summary")
print("  6. Connection error handling")
