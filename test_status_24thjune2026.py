import pytest
from playwright.sync_api import Playwright


def test_status_endpoint(before_each_test):
    """Test GET /status endpoint"""
    response = before_each_test.get("/status")
    
    # Assert status code is 200
    assert response.status == 200, f"Expected status 200, got {response.status}"
    
    # Get JSON response
    json_response = response.json()
    
    # Assert the response is {"status": "UP"}
    assert json_response == {"status": "UP"}, f"Expected {{'status': 'UP'}}, got {json_response}"
    
    print("Test passed! Response:", json_response)
