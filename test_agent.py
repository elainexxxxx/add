#!/usr/bin/env python3
import requests
import json

def test_agent():
    # Replace with your agent URL
    url = "http://localhost:8000/api/v1/run"
    
    # Create a new session
    session_response = requests.post(
        "http://localhost:8000/api/v1/sessions",
        json={"session_id": "test-session"}
    )
    
    if session_response.status_code != 200:
        print(f"Failed to create session: {session_response.text}")
        return
    
    # Test the add function
    payload = {
        "app_name": "app",
        "session_id": "test-session",
        "input": {
            "text": "What is 5 + 7?"
        }
    }
    
    response = requests.post(url, json=payload)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

if __name__ == "__main__":
    test_agent()
