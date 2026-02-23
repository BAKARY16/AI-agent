# 🎯 Configuration Complète - Agent IA UVCI

## ✅ Ce qui a été fait

### 1. Architecture du Projet

Le projet est maintenant complètement structuré avec tous les fichiers nécessaires :

```
uvci-ai-agent/
├── src/
│   ├── agent/core/
│   │   ├── agent.py          ✅ Agent LangGraph complet
│   │   └── __init__.py       ✅ Exports
│   ├── api/
│   │   ├── main.py           ✅ API FastAPI fonctionnelle
│   │   └── __init__.py       ✅ Exports
│   ├── tools/academic/
│   │   ├── tools.py          ✅ 3 outils académiques
│   │   └── __init__.py       ✅ Exports
│   ├── memory/
│   │   ├── repository.py     ✅ Système de mémoire
│   │   └── __init__.py       ✅ Exports
│   └── __init__.py           ✅ Package principal
├── config/
│   ├── settings.py           ✅ Configuration Pydantic
│   └── __init__.py          ✅ Exports
├── tests/
│   ├── unit/
│   │   └── test_agent.py     ✅ Tests unitaires
│   └── integration/
│       └── test_api.py       ✅ Tests d'intégration
├── scripts/
│   └── test_manual.py        ✅ Script de test interactif
├── docs/
│   ├── QUICKSTART.md         ✅ Guide de démarrage
│   └── DEVELOPMENT_PLAN.md   ℹ️ Plan de développement
├── requirements.txt          ✅ Dépendances mises à jour
├── Dockerfile               ✅ Configuration Docker
├── docker-compose.yml       ✅ Docker Compose
├── .env.example             ✅ Template environnement
└── .env                     ✅ Configuration locale
```

### 2. Technologies Utilisées

- **Framework Agent** : LangGraph 0.2.60
- **LLM** : LangChain avec support Anthropic Claude et OpenAI
- **API** : FastAPI 0.115.6
- **Tests** : Pytest 8.3.4
- **Deployment** : Docker + Docker Compose

### 3. Fonctionnalités Implémentées

#### Outils de l'Agent (src/tools/academic/tools.py)

1. **explain_concept** : Explique des concepts académiques
2. **search_course_content** : Recherche dans les cours  
3. **generate_exercises** : Génère des exercices personnalisés

#### Système de Mémoire (src/memory/repository.py)

- Gestion des conversations par session
- Historique des messages
- Métadonnées personnalisables

#### API REST (src/api/main.py)

- `GET /` : Page d'accueil
- `GET /health` : Status de l'API
- `POST /chat` : Interaction avec l'agent
- Documentation automatique Swagger

---

## 🚀 Comment Démarrer

### Option 1 : Démarrage Manuel

#### 1. Configurer l'environnement

Assurez-vous que votre fichier `.env` contient une clé API :

```env
# Option 1 : Anthropic Claude (recommandé)
ANTHROPIC_API_KEY=sk-ant-votre-clé-ici

# Option 2 : OpenAPI
OPENAI_API_KEY=sk-votre-clé-ici

ENVIRONMENT=development
LOG_LEVEL=INFO
```

#### 2. Activer l'environnement virtuel

```powershell
cd "c:\Users\USER\Documents\Mes projets\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent"
.\venv\Scripts\Activate.ps1
```

#### 3. Lancer l'API

```powershell
python -m uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000
```

#### 4. Accéder à l'interface

Ouvrez votre navigateur :
- **Documentation Swagger** : http://127.0.0.1:8000/docs
- **Documentation ReDoc** : http://127.0.0.1:8000/redoc  
- **Endpoint Principal** : http://127.0.0.1:8000/

### Option 2 : Test Interactif en Ligne de Commande

```powershell
cd "c:\Users\USER\Documents\Mes projets\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent"
.\venv\Scripts\Activate.ps1
python scripts/test_manual.py
```

Ce script vous permettra de :
- Tester l'agent avec des questions prédéfinies
- Interagir en mode conversationnel
- Voir les réponses en temps réel

### Option 3 : Docker

```bash
# Construction de l'image
docker build -t uvci-agent .

# Lancement avec docker-compose
docker-compose up

# L'API sera accessible sur http://localhost:8000
```

---

## 📊 Tester l'API

### Test avec PowerShell

```powershell
# Test simple
Invoke-WebRequest -Uri "http://127.0.0.1:8000/" -Method GET

# Test du chat
$body = @{
    message = "Explique-moi ce qu'est un réseau de neurones"
    user_id = "etudiant123"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/chat" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

### Test avec curl

```bash
# Endpoint racine
curl http://127.0.0.1:8000/

# Endpoint chat
curl -X POST "http://127.0.0.1:8000/chat" \
  -H "Content-Type: application/json" \
  -d  '{
    "message": "Génère des exercices sur Python niveau facile",
    "user_id": "test_user"
  }'
```

### Test avec Python

```python
import requests

# Test simple
response = requests.get("http://127.0.0.1:8000/")
print(response.json())

# Test de chat
chat_response = requests.post(
    "http://127.0.0.1:8000/chat",
    json={
        "message": "Explique-moi le machine learning",
        "user_id": "etudiant_456"
    }
)
print(chat_response.json())
```

---

## 🧪 Lancer les Tests

```powershell
# Activer l'environnement virtuel
.\venv\Scripts\Activate.ps1

# Tous les tests
pytest

# Tests unitaires seulement
pytest tests/unit/

# Tests d'intégration seulement
pytest tests/integration/

# Avec couverture
pytest --cov=src tests/
```

---

## 🎨 Interface Swagger Complète

Une fois l'API démarrée, accédez à http://127.0.0.1:8000/docs

Vous y trouverez :

### 1. GET / - Page d'accueil
Retourne les informations générales de l'API

### 2. GET /health - Status de santé
Vérifie que l'agent est initialisé et prêt

### 3. POST /chat - Interaction avec l'agent
Envoie un message et reçoit une réponse de l'agent

**Corps de la requête** :
```json
{
  "message": "Votre question ici",
  "user_id": "identifiant_utilisateur"
}
```

**Réponse** :
```json
{
  "response": "Réponse de l'agent",
  "success": true
}
```

---

## 🔧 Dépannage

### Problème : "No module named 'langchain'"

**Solution** :
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Problème : "Aucune clé API configurée"

**Solution** : Vérifiez que `.env` contient bien une clé valide :
- `ANTHROPIC_API_KEY` pour Claude
- `OPENAI_API_KEY` pour GPT-4

### Problème : Port 8000 déjà utilisé

**Solution 1** : Utilisez un autre port
```powershell
python -m uvicorn src.api.main:app --port 8080
```

**Solution 2** : Arrêtez le processus qui utilise le port
```powershell
# Trouver le processus
netstat -ano | findstr :8000

# Arrêter le processus (remplacez PID par le numéro)
taskkill /PID <PID> /F
```

### Problème : L'agent ne répond pas ou erreur de timeout

**Solutions** :
1. Vérifiez votre connexion internet
2. Vérifiez la validité de votre clé API
3. Vérifiez les quotas/limite de votre compte API

---

## 📚 Prochaines Étapes

1. **Ajouter plus d'outils** dans `src/tools/`
2. **Implémenter la persistance** avec PostgreSQL/pgvector
3. **Créer une interface web** avec React ou Streamlit
4. **Déployer sur le cloud** (AWS, Azùre, Heroku)
5. **Ajouter l'authentification** pour sécuriser l'API
6. **Améliorer les prompts** pour des réponses plus pertinentes

---

## 📖 Documentation

- [QUICKSTART.md](docs/QUICKSTART.md) : Guide de démarrage rapide
- [DEVELOPMENT_PLAN.md](docs/DEVELOPMENT_PLAN.md) : Plan de développement
- [ARCHITECTURE.md](ARCHITECTURE.md) : Architecture détaillée
- [METHODOLOGY.md](METHODOLOGIE.md) : Méthodologie de développement

---

## 💡 Exemples d'Utilisation

### Questions que l'agent peut traiter :

```
"Explique-moi ce qu'est un algorithme de tri"
"Génère 5 exercices sur les fonctions Python, niveau débutant"
"Recherche des cours sur le machine learning"
"Qu'est-ce que le deep learning ?"
"Comment fonctionne un réseau de neurones ?"
"Donne-moi un exemple d'application de l'IA dans la santé"
```

---

## ✅ Checklist de Vérification

Avant de démarrer, assurez-vous que :

- [ ] Python 3.11+ est installé
- [ ] L'environnement virtuel est activé
- [ ] Les dépendances sont installées (`pip list` doit montrer langchain, fastapi, etc.)
- [ ] Le fichier `.env` existe et contient une clé API valide
- [ ] Le port 8000 est disponible
- [ ] Vous avez une connexion internet

---

**Projet créé avec succès ! 🎉**

**Contactez l'équipe de développement pour toute question.**
