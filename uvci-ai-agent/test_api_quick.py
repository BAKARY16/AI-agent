"""Test rapide de l'API"""
import requests
import json

try:
    # Test endpoint racine
    print("🔍 Test de l'API sur http://localhost:8001...")
    response = requests.get("http://localhost:8001/")
    print(f"✅ API répond! Status: {response.status_code}")
    
    # Test endpoint chat
    print("\n💬 Test du chat...")
    chat_response = requests.post(
        "http://localhost:8001/chat",
        json={"message": "Bonjour, peux-tu te présenter?"},
        timeout=10
    )
    print(f"Status: {chat_response.status_code}")
    if chat_response.status_code == 200:
        data = chat_response.json()
        print(f"\n🤖 Réponse de l'agent:")
        print(f"Message: {data.get('response', 'N/A')[:200]}...")
        print(f"Type LLM: {data.get('llm_type', 'N/A')}")
        print("\n✅ Chat fonctionne!")
    else:
        print(f"❌ Erreur: {chat_response.text}")
        
except requests.exceptions.Timeout:
    print("❌ Timeout - l'API met trop de temps à répondre")
except requests.exceptions.ConnectionError:
    print("❌ Impossible de se connecter à l'API sur le port 8001")
except Exception as e:
    print(f"❌ Erreur: {e}")
