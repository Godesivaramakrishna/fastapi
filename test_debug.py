from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# Test register endpoint
try:
    response = client.post(
        "/register",
        json={
            "name": "Test User",
            "email": "test@example.com",
            "phone": 1234567890,
            "password": "testpassword123"
        }
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"Error occurred: {e}")
    import traceback
    traceback.print_exc()
