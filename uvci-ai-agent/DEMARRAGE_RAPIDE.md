# 🚀 DÉMARRAGE RAPIDE - Agent IA UVCI

## ✅ Le projet est prêt !

Tous les fichiers ont été créés et configurés. Voici comment démarrer :

---

## 🎯 Option 1 : Interface Web (API) - **RECOMMANDÉ**

### Démarrage en 1 commande :

```powershell
.\start_api.ps1
```

Puis ouvrez votre navigateur sur :
- **http://127.0.0.1:8000/docs** - Interface Swagger interactive 🌟
- **http://127.0.0.1:8000** - Page d'accueil de l'API

### Tester l'API

Une fois l'API lancée, testez avec PowerShell :

```powershell
# Test simple
Invoke-WebRequest -Uri "http://127.0.0.1:8000/health"

# Test de chat
$body = @{
    message = "Explique-moi ce qu'est un réseau de neurones"
    user_id = "etudiant123"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/chat" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

---

## 💬 Option 2 : Test Interactif en Console

### Démarrage en 1 commande :

```powershell
.\test_agent.ps1
```

Cela lancera un mode interactif où vous pouvez :
- Voir des tests prédéfinis
- Poser vos propres questions à l'agent
- Voir les réponses en temps réel

---

## 📋 Avant de Commencer

### 1. Vérifiez votre clé API

Assurez-vous que `.env` contient votre clé API :

```env
# Pour Anthropic Claude (recommandé)
ANTHROPIC_API_KEY=sk-ant-votre-vraie-clé-ici

# OU pour OpenAI
OPENAI_API_KEY=sk-votre-vraie-clé-ici
```

**Obtenir une clé API :**
- Anthropic Claude : https://console.anthropic.com/
- OpenAI GPT-4 : https://platform.openai.com/

### 2. Vérifiez Python

```powershell
python --version
# Doit afficher Python 3.11 ou 3.13
```

---

## 📊 Interface Swagger

L'interface Swagger (http://127.0.0.1:8000/docs) vous permet de :

1. **Voir tous les endpoints** disponibles
2. **Tester directement** les requêtes depuis le navigateur
3. **Voir la documentation** complète de l'API
4. **Explorer les schémas** de données

### Endpoints Disponibles :

- `GET /` - Page d'accueil de l'API
- `GET /health` - Vérifier le statut de l'agent
- `POST /chat` - Envoyer un message à l'agent

---

## 🎨 Exemples d'Utilisation

### Dans l'interface Swagger :

1. Allez sur http://127.0.0.1:8000/docs
2. Cliquez sur `POST /chat`
3. Cliquez sur "Try it out"
4. Entrez un message :
   ```json
   {
     "message": "Génère 5 exercices sur Python niveau débutant",
     "user_id": "etudiant_001"
   }
   ```
5. Cliquez sur "Execute"
6. Voyez la réponse de l'agent !

### Questions Exemples :

```
"Explique-moi ce qu'est un algorithme de tri"
"Génère 5 exercices sur les boucles Python, niveau facile"
"Recherche des cours sur le machine learning"
"Comment fonctionne un réseau de neurones ?"
"Qu'est-ce que le deep learning ?"
```

---

## 🔧 Commandes Utiles

### Installer/Réinstaller les dépendances :

```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Lancer l'API manuellement :

```powershell
.\venv\Scripts\Activate.ps1
python -m uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000
```

### Lancer les tests :

```powershell
.\venv\Scripts\Activate.ps1
pytest
```

---

## 🐳 Utilisation avec Docker

```bash
# Construction
docker build -t uvci-agent .

# Lancement
docker-compose up

# L'API sera sur http://localhost:8000
```

---

## 📚 Structure du Projet

```
uvci-ai-agent/
├── src/
│   ├── agent/         # Logique de l'agent LangGraph
│   ├── api/           # API FastAPI
│   ├── tools/         # Outils disponibles pour l'agent
│   └── memory/        # Système de mémoire
├── tests/             # Tests unitaires et d'intégration
├── scripts/           # Scripts utilitaires
├── docs/              # Documentation détaillée
├── start_api.ps1      # 🚀 Script de démarrage API
├── test_agent.ps1     # 💬 Script de test interactif
└── SETUP_COMPLET.md   # 📖 Guide complet
```

---

## 🆘 Aide

### Problème : "Module not found"

```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Problème : "Aucune clé API configurée"

Vérifiez que `.env` existe et contient une clé valide.

### Problème : Port 8000 occupé

Utilisez un autre port :

```powershell
python -m uvicorn src.api.main:app --port 8080
```

---

## 📖 Documentation Complète

- **[SETUP_COMPLET.md](SETUP_COMPLET.md)** - Guide de configuration complet
- **[docs/QUICKSTART.md](docs/QUICKSTART.md)** - Guide de démarrage rapide
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Architecture du système
- **[DEVELOPMENT_PLAN.md](docs/DEVELOPMENT_PLAN.md)** - Plan de développement

---

## 🎉 Vous êtes prêt !

Le projet est **100% fonctionnel** et prêt à être utilisé.

**Commencez maintenant :**

```powershell
.\start_api.ps1
```

Puis ouvrez : **http://127.0.0.1:8000/docs**

---

**Bon développement ! 🚀**
