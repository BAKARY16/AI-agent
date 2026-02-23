"""
Script de test complet pour vérifier toutes les fonctionnalités du système.
"""

import requests
import json
import time
from typing import Dict


BASE_URL = "http://localhost:8001"


def test_health():
    """Test l'endpoint de santé"""
    print("\n🔍 Test 1: Health Check")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ API Status: {data['status']}")
            print(f"   Mode: {data['mode']}")
            print(f"   Message: {data['message']}")
            return True
        else:
            print(f"❌ Échec: Status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Erreur: {e}")
        print("   L'API n'est pas démarrée sur le port 8001")
        return False


def test_chat():
    """Test l'endpoint de chat"""
    print("\n🔍 Test 2: Chat avec l'agent")
    try:
        payload = {
            "message": "Qu'est-ce qu'un réseau de neurones ?",
            "session_id": "test_session"
        }
        
        print(f"   Envoi: {payload['message']}")
        start_time = time.time()
        
        response = requests.post(
            f"{BASE_URL}/api/chat",
            json=payload,
            timeout=60
        )
        
        latency = (time.time() - start_time) * 1000
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Réponse reçue en {latency:.0f}ms")
            print(f"   Modèle: {data['model_used']}")
            print(f"   Réponse (extrait): {data['response'][:100]}...")
            return True
        else:
            print(f"❌ Échec: Status {response.status_code}")
            print(f"   Erreur: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def test_stats():
    """Test l'endpoint de statistiques"""
    print("\n🔍 Test 3: Statistiques")
    try:
        response = requests.get(f"{BASE_URL}/api/stats", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Statistiques récupérées")
            print(f"   Total interactions: {data['total_interactions']}")
            print(f"   Feedback positif: {data['positive_feedback']}")
            print(f"   Feedback négatif: {data['negative_feedback']}")
            print(f"   Taux de satisfaction: {data['satisfaction_rate']}%")
            print(f"   Prêt pour training: {'Oui' if data['training_ready'] else 'Non (besoin de 10+ positifs)'}")
            return True
        else:
            print(f"❌ Échec: Status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def test_feedback():
    """Test l'endpoint de feedback"""
    print("\n🔍 Test 4: Feedback utilisateur")
    try:
        payload = {
            "session_id": "test_session",
            "message_id": "msg_001",
            "feedback_type": "positive",
            "comment": "Excellente réponse !"
        }
        
        response = requests.post(
            f"{BASE_URL}/api/feedback",
            json=payload,
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Feedback enregistré")
            print(f"   Message: {data['message']}")
            return True
        else:
            print(f"❌ Échec: Status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def test_multiple_chats():
    """Test plusieurs questions variées"""
    print("\n🔍 Test 5: Questions multiples")
    
    questions = [
        "Explique la régression linéaire",
        "Qu'est-ce que le machine learning ?",
        "Comment fonctionne la descente de gradient ?"
    ]
    
    success_count = 0
    
    for i, question in enumerate(questions, 1):
        try:
            print(f"\n   Question {i}: {question}")
            
            response = requests.post(
                f"{BASE_URL}/api/chat",
                json={"message": question},
                timeout=60
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"   ✅ Réponse OK ({data['latency_ms']}ms)")
                success_count += 1
            else:
                print(f"   ❌ Échec")
        except Exception as e:
            print(f"   ❌ Erreur: {e}")
    
    print(f"\n✅ {success_count}/{len(questions)} questions réussies")
    return success_count == len(questions)


def run_all_tests():
    """Exécute tous les tests"""
    print("="*60)
    print("🧪 TEST COMPLET DU SYSTÈME UVCI AI AGENT")
    print("="*60)
    
    results = []
    
    # Test 1: Health
    results.append(("Health Check", test_health()))
    
    # Test 2: Chat
    results.append(("Chat Simple", test_chat()))
    
    # Test 3: Stats
    results.append(("Statistiques", test_stats()))
    
    # Test 4: Feedback
    results.append(("Feedback", test_feedback()))
    
    # Test 5: Multiple chats
    results.append(("Questions Multiples", test_multiple_chats()))
    
    # Résumé
    print("\n" + "="*60)
    print("📊 RÉSUMÉ DES TESTS")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print(f"\n{'='*60}")
    print(f"Score: {passed}/{total} ({passed/total*100:.0f}%)")
    print(f"{'='*60}\n")
    
    if passed == total:
        print("🎉 TOUS LES TESTS SONT PASSÉS !")
        print("\n💡 Prochaines étapes :")
        print("   1. Utilisez l'interface : http://localhost:3001")
        print("   2. Donnez du feedback sur les réponses")
        print("   3. Après 10+ feedbacks positifs, lancez le fine-tuning :")
        print("      python scripts/train_model.py --base-data --user-data")
    else:
        print("⚠️ Certains tests ont échoué")
        print("\n🔧 Vérifications :")
        print("   - L'API est-elle démarrée ? (python -m uvicorn src.api.main:app --reload --port 8001)")
        print("   - Le token Hugging Face est-il configuré dans .env ?")
        print("   - Les routes /api/chat et /api/feedback sont-elles actives ?")


if __name__ == "__main__":
    run_all_tests()
