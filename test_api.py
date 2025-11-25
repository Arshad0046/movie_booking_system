import requests
import json

BASE_URL = "http://127.0.0.1:8000/api"

def test_api():
    print("=== Testing Movie Ticket Booking System ===\n")
    
    # Test Registration
    print("1. Testing User Registration...")
    reg_data = {
        "email": "testuser@example.com",
        "username": "testuser",
        "password": "testpass123",
        "password2": "testpass123",
        "first_name": "Test",
        "last_name": "User"
    }
    
    try:
        reg_response = requests.post(f"{BASE_URL}/signup/", json=reg_data)
        print(f"Registration Status: {reg_response.status_code}")
        if reg_response.status_code == 201:
            print("✅ Registration Successful!")
        else:
            print(f"❌ Registration Failed: {reg_response.text}")
    except Exception as e:
        print(f"❌ Registration Error: {e}")
    
    # Test Login
    print("\n2. Testing User Login...")
    login_data = {
        "email": "testuser@example.com",
        "password": "testpass123"
    }
    
    try:
        login_response = requests.post(f"{BASE_URL}/login/", json=login_data)
        print(f"Login Status: {login_response.status_code}")
        
        if login_response.status_code == 200:
            login_result = login_response.json()
            token = login_result.get('access')
            print("✅ Login Successful!")
            print(f"Token: {token[:50]}...")
            
            # Test Protected Endpoint
            headers = {'Authorization': f'Bearer {token}'}
            movies_response = requests.get(f"{BASE_URL}/movies/", headers=headers)
            print(f"\n3. Testing Movies API...")
            print(f"Movies Status: {movies_response.status_code}")
            
            if movies_response.status_code == 200:
                print("✅ Movies API Working!")
            else:
                print(f"❌ Movies API Failed: {movies_response.text}")
                
        else:
            print(f"❌ Login Failed: {login_response.text}")
            
    except Exception as e:
        print(f"❌ Login Error: {e}")

if __name__ == "__main__":
    test_api()