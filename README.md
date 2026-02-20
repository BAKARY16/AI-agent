# 🎓 UVCI AI Academic Assistant

Assistant IA académique professionnel avec **raisonnement avancé** pour l'Université Virtuelle de Côte d'Ivoire (UVCI).

**👨‍💻 Développé par : BAKARY SINON**
**🏛️ Organisation : Fablab UVCI**
**🚀 Projet : Agent IA Conversationnel Intelligent**

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-green.svg)
![React](https://img.shields.io/badge/react-18.3-61dafb.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688.svg)
![Groq](https://img.shields.io/badge/Groq_AI-Ultra_Fast-orange.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

---

## 🎯 Structure du Projet

```
Ai-agent/
├── Server/                    # 🔧 Backend Python (FastAPI + Hugging Face)
│   ├── app/                  # Code source
│   │   ├── api/             # Routes API
│   │   ├── core/            # Configuration
│   │   ├── models/          # Schémas Pydantic
│   │   ├── services/        # Services (IA, Logging)
│   │   └── utils/           # Utilitaires
│   ├── data/                # Données & interactions
│   ├── logs/                # Logs applicatifs
│   ├── .env                 # Configuration
│   ├── requirements.txt     # Dépendances Python
│   ├── run.py              # Script de démarrage
│   └── README.md           # Documentation backend
│
├── uvci-ai-agent/           # 🎨 Frontend React (Interface utilisateur)
│   ├── frontend/           # Code React
│   ├── start_frontend.ps1  # Script de démarrage
│   ├── NETTOYER.ps1        # ⚠️ À EXÉCUTER (nettoie les fichiers backend)
│   └── README_NOUVEAU.md   # Documentation frontend
│
├── GUIDE_CONFIGURATION.md   # 📖 Guide de configuration complet
├── QUICKSTART.md           # 🚀 Démarrage rapide
└── README.md               # ← Ce fichier
```

---

## ⚡ Démarrage Ultra-Rapide

### 1️⃣ Nettoyer le Frontend (Une seule fois)

```powershell
cd uvci-ai-agent
.\NETTOYER.ps1
```

### 2️⃣ Démarrer le Backend

```bash
# Terminal 1
cd Server
python run.py
```

🌐 Backend actif sur : **http://localhost:8001**

### 3️⃣ Démarrer le Frontend

```powershell
# Terminal 2
cd uvci-ai-agent
.\start_frontend.ps1
```

🌐 Frontend actif sur : **http://localhost:5173**

### 4️⃣ Utiliser l'Application

Ouvrir http://localhost:5173 et taper une question !

---

## 🤖 Modèles IA Utilisés

| Modèle | Paramètres | Type | Availability |
|------|-----------|------|--------------|
| **meta-llama/Llama-3.1-8B-Instruct** | 8B | Principal | ✅ Gratuit |
| **mistralai/Mistral-7B-Instruct-v0.2** | 7B | Fallback | ✅ Gratuit |
| **meta-llama/Llama-3.2-3B-Instruct** | 3B | Léger | ✅ Gratuit |

Tous disponibles **gratuitement** via l'API Hugging Face !

---

## 📖 Documentation

| Document | Description |
|----------|-------------|
| **[GUIDE_CONFIGURATION.md](GUIDE_CONFIGURATION.md)** | 🎯 Guide complet (COMMENCEZ ICI) |
| **[QUICKSTART.md](QUICKSTART.md)** | 🚀 Démarrage rapide 5 min |
| **[Server/README.md](Server/README.md)** | 🔧 Documentation backend |
| **[uvci-ai-agent/README_NOUVEAU.md](uvci-ai-agent/README_NOUVEAU.md)** | 🎨 Documentation frontend |

---

## 🔑 Configuration (Optionnel)

Le projet fonctionne en **mode DEMO** sans configuration.

Pour utiliser les **vrais modèles IA** :

1. Créer compte gratuit : https://huggingface.co/join
2. Obtenir token : https://huggingface.co/settings/tokens
3. Éditer `Server/.env` :
   ```env
   HUGGINGFACE_API_KEY=hf_votre_token_ici
   DEMO_MODE=false
   ```

---

## 🎯 Fonctionnalités

### Backend (Server/)

- ✅ API RESTful FastAPI professionnelle
- ✅ 3 modèles Hugging Face avec fallback intelligent
- ✅ Mode démo (fonctionne sans API key)
- ✅ Logging automatique des interactions
- ✅ Système de feedback utilisateur
- ✅ Statistiques en temps réel
- ✅ Health monitoring
- ✅ Documentation OpenAPI auto-générée

### Frontend (uvci-ai-agent/)

- ✅ Interface React + TypeScript moderne
- ✅ Chat interactif responsive
- ✅ Support markdown dans les réponses
- ✅ Indicateurs de chargement
- ✅ Gestion d'erreurs claire
- ✅ Auto-scroll messages
- ✅ Design professionnel Tailwind CSS

---

## 📡 API Endpoints

| Endpoint | Méthode | Description |
|----------|---------|-------------|
| `/` | GET | Information API |
| `/api/health` | GET | Health check |
| `/api/chat` | POST | Envoyer message |
| `/api/feedback` | POST | Feedback utilisateur |
| `/api/stats` | GET | Statistiques |
| `/docs` | GET | Documentation interactive |

---

## 🏗️ Architecture

```
┌──────────────────────────────────┐
│   Frontend (React TS + Vite)     │
│   localhost:5173                 │
│   uvci-ai-agent/frontend/        │
└──────────────┬───────────────────┘
               │ HTTP/REST
┌──────────────▼───────────────────┐
│   Backend (FastAPI)              │
│   localhost:8001                 │
│   Server/app/                    │
└──────────────┬───────────────────┘
               │ Hugging Face API
┌──────────────▼───────────────────┐
│   Modèles IA                     │
│   Llama-3.1-8B / Mistral-7B      │
│   Gratuit via Hugging Face       │
└──────────────────────────────────┘
```

---

## 🧪 Test de l'API

```bash
cd Server
python test_api.py
```

Teste automatiquement tous les endpoints :
- ✅ Health check
- ✅ Chat
- ✅ Feedback
- ✅ Statistics

---

## 📊 Données

Les conversations sont sauvegardées dans `Server/data/interactions/` :

- `interactions_YYYY-MM-DD.jsonl` : Conversations
- `feedback.jsonl` : Feedbacks
- `training_dataset.jsonl` : Dataset d'entraînement
- `stats.json` : Statistiques

---

## 🐛 Dépannage

### Backend ne démarre pas

```bash
cd Server
pip install -r requirements.txt
python run.py
```

### Frontend ne se connecte pas

1. Vérifier que le backend tourne : http://localhost:8001/health
2. Vérifier CORS dans `Server/.env`

### Port déjà utilisé

```powershell
# Windows - Port 8001
netstat -ano | findstr :8001
taskkill /PID <PID> /F

# Port 5173
netstat -ano | findstr :5173
taskkill /PID <PID> /F
```

---

## 📝 Stack Technique

### Backend

- **FastAPI** 0.115+ : Framework API moderne
- **Hugging Face Hub** : Intégration modèles IA
- **Pydantic** : Validation données
- **Uvicorn** : Serveur ASGI rapide

### Frontend

- **React** 18.3 : Framework UI
- **TypeScript** 5.7 : Typage statique
- **Vite** 6.0 : Build tool ultra-rapide
- **Tailwind CSS** 3.4 : Styling utilitaire
- **Axios** : Client HTTP
- **React Markdown** : Rendu markdown

---

## 🚀 Déploiement (Futur)

### Frontend
- **Vercel** : `cd uvci-ai-agent/frontend && npm run build`
- **Netlify** : Deploy `frontend/dist/`
- **GitHub Pages** : Static hosting

### Backend
- **Railway** : Deploy rapide
- **Render** : Free tier disponible
- **Heroku** : Support Python natif

---

## 🤝 Contribution

Les contributions sont bienvenues !

1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit (`git commit -m 'Add AmazingFeature'`)
4. Push (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

---

## 📄 Licence

MIT License - Libre d'utilisation

---

## 🙏 Remerciements

- **Hugging Face** pour l'API gratuite et les modèles
- **Meta AI** pour Llama 3.1 & 3.2
- **Mistral AI** pour Mistral 7B
- **FastAPI** pour le framework moderne
- **UVCI** pour le projet académique

---

## 📞 Support

- 📖 **Documentation complète** : [GUIDE_CONFIGURATION.md](GUIDE_CONFIGURATION.md)
- 📖 **Démarrage rapide** : [QUICKSTART.md](QUICKSTART.md)
- 🌐 **API Docs** : http://localhost:8001/docs
- 📊 **Statistiques** : http://localhost:8001/api/stats

---

**Fait avec ❤️ pour l'UVCI** 🎓

**Version 1.0.0** - Février 2026
#   A I - a g e n t  
 