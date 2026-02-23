"""
Test script for UVCI AI Assistant API
"""
import httpx
import json
import asyncio
from datetime import datetime


API_BASE_URL = "http://localhost:8001"


async def test_health():
    """Test health endpoint"""
    print("\n🏥 Testing /api/health endpoint...")
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{API_BASE_URL}/api/health")
            print(f"   Status Code: {response.status_code}")
            print(f"   Response: {json.dumps(response.json(), indent=2)}")
            return response.status_code == 200
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False


async def test_chat():
    """Test chat endpoint"""
    print("\n💬 Testing /api/chat endpoint...")
    try:
        async with httpx.AsyncClient() as client:
            # Test 1: Simple question
            payload = {
                "message": "Expliquez-moi la photosynthèse"
            }
            response = await client.post(
                f"{API_BASE_URL}/api/chat",
                json=payload,
                timeout=30.0
            )
            print(f"   Status Code: {response.status_code}")
            data = response.json()
            print(f"   Response: {data['response'][:200]}...")
            print(f"   Conversation ID: {data['conversation_id']}")
            print(f"   Model Used: {data['model_used']}")

            # Test 2: With conversation ID
            payload2 = {
                "message": "Donnez-moi un exemple simple",
                "conversation_id": data['conversation_id']
            }
            response2 = await client.post(
                f"{API_BASE_URL}/api/chat",
                json=payload2,
                timeout=30.0
            )
            print(f"\n   Follow-up Status Code: {response2.status_code}")
            data2 = response2.json()
            print(f"   Follow-up Response: {data2['response'][:200]}...")

            return response.status_code == 200 and response2.status_code == 200
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False


async def test_feedback():
    """Test feedback endpoint"""
    print("\n👍 Testing /api/feedback endpoint...")
    try:
        async with httpx.AsyncClient() as client:
            payload = {
                "conversation_id": "test_conv_123",
                "message_id": "test_msg_456",
                "feedback_type": "positive",
                "comment": "Excellent explanation!"
            }
            response = await client.post(
                f"{API_BASE_URL}/api/feedback",
                json=payload
            )
            print(f"   Status Code: {response.status_code}")
            print(f"   Response: {json.dumps(response.json(), indent=2)}")
            return response.status_code == 200
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False


async def test_stats():
    """Test stats endpoint"""
    print("\n📊 Testing /api/stats endpoint...")
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{API_BASE_URL}/api/stats")
            print(f"   Status Code: {response.status_code}")
            print(f"   Response: {json.dumps(response.json(), indent=2)}")
            return response.status_code == 200
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False


async def test_root():
    """Test root endpoint"""
    print("\n🏠 Testing / endpoint...")
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(API_BASE_URL)
            print(f"   Status Code: {response.status_code}")
            print(f"   Response: {json.dumps(response.json(), indent=2)}")
            return response.status_code == 200
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False


async def main():
    """Run all tests"""
    print("="*60)
    print("🧪 UVCI AI Assistant API Test Suite")
    print("="*60)
    print(f"   Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   API URL: {API_BASE_URL}")

    results = {}
    results['root'] = await test_root()
    results['health'] = await test_health()
    results['chat'] = await test_chat()
    results['feedback'] = await test_feedback()
    results['stats'] = await test_stats()

    print("\n" + "="*60)
    print("📋 Test Results Summary")
    print("="*60)

    all_passed = True
    for test_name, passed in results.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"   {test_name.ljust(15)}: {status}")
        if not passed:
            all_passed = False

    print("\n" + "="*60)
    if all_passed:
        print("🎉 All tests passed! API is working correctly.")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
    print("="*60)

    return all_passed


if __name__ == "__main__":
    asyncio.run(main())
