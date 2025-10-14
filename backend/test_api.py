"""
Simple test script to verify the API endpoints are working correctly.
Run this script to test the backend without needing a frontend.
"""

import requests
import json
import time
import sys


def test_health_endpoints(base_url: str):
    """Test health check endpoints."""
    print("🔍 Testing health endpoints...")
    
    # Test root endpoint
    try:
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            print("✅ Root endpoint working")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Root endpoint failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Root endpoint error: {e}")
    
    # Test health endpoint
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print("✅ Health endpoint working")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Health endpoint failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Health endpoint error: {e}")
    
    # Test API health endpoint
    try:
        response = requests.get(f"{base_url}/api/v1/")
        if response.status_code == 200:
            print("✅ API health endpoint working")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ API health endpoint failed: {response.status_code}")
    except Exception as e:
        print(f"❌ API health endpoint error: {e}")


def test_ai_service(base_url: str):
    """Test AI service connection."""
    print("\n🤖 Testing AI service...")
    
    try:
        response = requests.get(f"{base_url}/api/v1/test-ai")
        if response.status_code == 200:
            result = response.json()
            print("✅ AI service test completed")
            print(f"   Status: {result.get('status')}")
            print(f"   Message: {result.get('message')}")
            print(f"   AI Service Status: {result.get('ai_service_status')}")
            return result.get('ai_service_status') == 'healthy'
        else:
            print(f"❌ AI service test failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ AI service test error: {e}")
        return False


def test_log_analysis(base_url: str):
    """Test log analysis endpoint."""
    print("\n📊 Testing log analysis...")
    
    # Sample error logs to test
    test_logs = [
        "TypeError: Cannot read property 'length' of undefined at Object.<anonymous> (/app/src/components/UserList.js:15:23)",
        "ConnectionError: Failed to connect to database 'mydb' on server 'localhost'",
        "SyntaxError: Unexpected token '}' in /app/src/utils.js at line 42",
        "MemoryError: Out of memory while processing large dataset",
        "FileNotFoundError: [Errno 2] No such file or directory: 'config.json'"
    ]
    
    for i, log in enumerate(test_logs, 1):
        print(f"\n   Test {i}: {log[:50]}...")
        
        try:
            payload = {"log": log}
            response = requests.post(
                f"{base_url}/api/v1/analyze-log",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Analysis successful")
                print(f"      Category: {result.get('category')}")
                print(f"      Confidence: {result.get('confidence', 'N/A')}")
                print(f"      Explanation: {result.get('explanation', '')[:100]}...")
            else:
                print(f"   ❌ Analysis failed: {response.status_code}")
                print(f"      Error: {response.text}")
                
        except Exception as e:
            print(f"   ❌ Analysis error: {e}")
        
        # Small delay between requests
        time.sleep(1)


def main():
    """Main test function."""
    base_url = "http://localhost:8000"
    
    print("🚀 Starting API Tests")
    print("=" * 50)
    
    # Test if server is running
    try:
        response = requests.get(f"{base_url}/", timeout=5)
        print("✅ Server is running")
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running. Please start the server first:")
        print("   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Server connection error: {e}")
        sys.exit(1)
    
    # Run tests
    test_health_endpoints(base_url)
    
    ai_healthy = test_ai_service(base_url)
    
    if ai_healthy:
        test_log_analysis(base_url)
    else:
        print("\n⚠️  Skipping log analysis tests due to AI service issues")
        print("   Make sure your OpenAI API key is set correctly in the .env file")
    
    print("\n" + "=" * 50)
    print("🏁 Tests completed!")
    
    if not ai_healthy:
        print("\n💡 To fix AI service issues:")
        print("   1. Check your .env file has a valid OPENAI_API_KEY")
        print("   2. Ensure you have sufficient OpenAI API credits")
        print("   3. Check your internet connection")


if __name__ == "__main__":
    main()
