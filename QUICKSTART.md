# 🚀 Guide de Démarrage Rapide - UVCI AI Assistant

Ce guide vous aidera à démarrer rapidement avec le projet UVCI AI Assistant.

## ⚡ Installation Rapide (5 minutes)

### 1. Prérequis

- Python 3.9+ installé
- Node.js 16+ installé (pour le frontend)
- Un terminal/invite de commandes

### 2. Clone et Navigation

```bash
cd Ai-agent
```

### 3. Configuration du Backend

```bash
cd Server

# Installer les dépendances
pip install -r requirements.txt

# Le fichier .env est déjà configuré en mode démo
# Pour utiliser un vrai modèle, ajoutez votre clé Hugging Face dans .env
```

### 4. Obtenir une Clé API Hugging Face (Gratuit - Optionnel)

1. Créer un compte sur https://huggingface.co
2. Aller sur https://huggingface.co/settings/tokens
3. Créer un nouveau token (READ permission suffit)
4. Copier le token

5. Éditer le fichier `Server/.env` et remplacer :
   ```env
   HUGGINGFACE_API_KEY=
   ```
   par :
   ```env
   HUGGINGFACE_API_KEY=hf_VotreCléIci
   ```

6. Désactiver le mode démo :
   ```env
   DEMO_MODE=false
   ```

### 5. Lancer le Backend

```bash
# Option 1: Avec le script de démarrage
python run.py

# Option 2: Directement avec uvicorn
python -m uvicorn app.main:app --host 0.0.0.0 --port 8001 --reload
```

Le serveur démarre sur **http://localhost:8001**

✅ Pour vérifier : http://localhost:8001/docs (documentation interactive)

### 6. Lancer le Frontend

Ouvrir un **nouveau terminal** :

```bash
cd ../frontend

# Installer les dépendances (première fois seulement)
npm install

# Lancer le serveur de développement
npm run dev
```

Le frontend démarre sur **http://localhost:5173**

## 🎯 Utilisation

1. Ouvrir http://localhost:5173 dans votre navigateur
2. Taper une question académique (en français)
3. L'assistant IA répond automatiquement

### Exemples de Questions

- "Expliquez-moi la photosynthèse"
- "Comment fonctionne un algorithme de tri ?"
- "Qu'est-ce que Python ?"
- "Donnez-moi un exemple de boucle for"

## 🔧 Résolution des Problèmes Courants

### Erreur : "Port 8001 already in use"

```bash
# Windows
netstat -ano | findstr :8001
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8001 | xargs kill -9
```

### Erreur : "Module not found"

```bash
# Réinstaller les dépendances
pip install -r requirements.txt
```

### Frontend ne se connecte pas au Backend

1. Vérifier que le backend tourne sur http://localhost:8001
2. Vérifier les CORS dans `Server/.env` :
   ```env
   CORS_ORIGINS=["http://localhost:5173", "http://localhost:3000"]
   ```

## 📊 Tester l'API

Un script de test est fourni :

```bash
# S'assurer que le serveur tourne
# Dans un nouveau terminal :
cd Server
python test_api.py
```

Cela teste tous les endpoints :
- ✅ Health check
- ✅ Chat
- ✅ Feedback
- ✅ Statistics

## 🎓 Architecture Simplifiée

```
Browser (localhost:5173)
    ↓
React Frontend
    ↓
FastAPI Backend (localhost:8001)
    ↓
Hugging Face API (Llama-3.1-8B)
    ↓
Response
```

## 📁 Structure du Projet

```
Ai-agent/
├── Server/              # Backend Python
│   ├── app/            # Code source
│   ├── data/           # Données & interactions
│   ├── logs/           # Logs applicatifs
│   ├── .env            # Configuration
│   └── run.py          # Script de démarrage
│
├── frontend/           # Interface React
│   └── src/
│       └── App.tsx     # Interface de chat
│
└── README.md          # Documentation complète
```

## 🔑 Variables d'Environnement Importantes

Dans `Server/.env` :

```env
# API Key (optionnel, pour mode production)
HUGGINGFACE_API_KEY=hf_votre_cle_ici

# Modèles (recommandés)
PRIMARY_MODEL=meta-llama/Llama-3.1-8B-Instruct
FALLBACK_MODEL=mistralai/Mistral-7B-Instruct-v0.2

# Mode démo (affichera des réponses pré-programmées)
DEMO_MODE=true  # Mettre à false avec une vraie clé API
```

## 📚 Prochaines Étapes

1. ✅ **[FAIT]** Backend configuré
2. ✅ **[FAIT]** Frontend fonctionnel
3. 🔄 **[OPTIONNEL]** Ajouter votre clé Hugging Face pour modèles réels
4. 🔄 **[OPTIONNEL]** Déployer en production (Railway, Render, etc.)
5. 🔄 **[OPTIONNEL]** Fine-tuner le modèle avec vos propres données

## 💡 Astuces

- **Mode Démo** : Fonctionne sans clé API, idéal pour tester
- **Logs** : Consultez `Server/logs/` pour debug
- **Interactions** : Toutes les conversations sont sauvegardées dans `Server/data/interactions/`
- **Stats** : Visitez http://localhost:8001/api/stats pour les statistiques

## 🆘 Support

- 📖 Documentation complète : `Server/README.md`
- 🌐 API Docs interactive : http://localhost:8001/docs
- 📊 Stats API : http://localhost:8001/api/stats
- 🏥 Health check : http://localhost:8001/api/health

---

**Bon développement ! 🚀**
