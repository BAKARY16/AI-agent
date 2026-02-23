# 🎓 Agent IA UVCI - Système Complet avec Apprentissage Automatique

## 🌟 Qu'est-ce que c'est ?

Un **assistant IA académique** pour l'UVCI qui :
- ✅ **Répond** aux questions académiques (IA, Python, maths...)
- ✅ **Apprend** continuellement de vos interactions
- ✅ **S'améliore** avec le feedback utilisateur
- ✅ **100% GRATUIT** via Hugging Face Mistral-7B

---

## 🚀 Démarrage Ultra-Rapide

### 1. Lancez l'API (Terminal 1)

```powershell
cd c:\Users\USER\Documents\"Mes projets"\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent
.\venv\Scripts\activate
python -m uvicorn src.api.main:app --reload --port 8001
```

### 2. Lancez le Frontend (Terminal 2)

```powershell
cd frontend
npm run dev
```

### 3. Ouvrez votre navigateur

```
👉 http://localhost:3001
```

**C'est Prêt !** 🎉

---

## 🎯 Fonctionnalités Principales

### 1. Chat Intelligent
- Réponses académiques précises
- Support multilingue (français/anglais)
- Génération d'exercices
- Recherche de cours

### 2. Apprentissage Continu
- ✅ Réponses simulées intelligentes  
- Enregistre automatiquement toutes les conversations
- Capture le feedback utilisateur (👍/👎)
- Construit un dataset personnalisé

### 3. Fine-Tuning IA
- Entraînez votre propre modèle spécialisé UVCI
- Utilise LoRA (efficient fine-tuning)
- S'améliore avec les vraies interactions

---

## 💬 Questions à Tester

```
"Qu'est-ce qu'un réseau de neurones ?"
"Explique la régression linéaire"
"Génère 3 exercices Python niveau facile"
"Comment fonctionne la descente de gradient ?"
"Recherche des cours sur l'IA"
```

---

## 📊 Architecture du Système

```
┌──────────────┐
│  Utilisateur │
└──────┬───────┘
       │
       ▼
┌──────────────────────┐
│  Frontend React      │
│  (Port 3001)         │
│  - Chat interface    │
│  - Feedback buttons  │
└──────┬───────────────┘
       │
       ▼
┌──────────────────────┐
│  API FastAPI         │
│  (Port 8001)         │
│  - /api/chat         │
│  - /api/feedback     │
│  - /api/stats        │
└──────┬───────────────┘
       │
       ▼
┌──────────────────────┐
│  Agent IA            │
│  - Hugging Face API  │
│  - Mistral-7B        │
│  - InteractionLogger │
└──────┬───────────────┘
       │
       ▼
┌──────────────────────┐
│  Data Storage        │
│  - interactions/     │
│  - training_data/    │
│  - stats.json        │
└──────────────────────┘
```

---

## 📚 Documentation Complète

| Guide | Description |
|-------|-------------|
| [GUIDE_APPRENTISSAGE.md](GUIDE_APPRENTISSAGE.md) | 🎓 **Guide complet d'apprentissage automatique** |
| [GUIDE_HUGGINGFACE_COMPLET.md](GUIDE_HUGGINGFACE_COMPLET.md) | 🤗 Configuration Hugging Face détaillée |
| [HUGGINGFACE_INTEGRATION.md](HUGGINGFACE_INTEGRATION.md) | 🔧 Documentation technique |
| [DEMARRAGE_RAPIDE_REACT.md](DEMARRAGE_RAPIDE_REACT.md) | ⚛️ Guide frontend React |
| [ARCHITECTURE.md](ARCHITECTURE.md) | 🏗️ Architecture technique |

---

## 🎯 Fonctionnalités Détaillées

### ✅ Actuellement Actives

- **Chat intelligent** avec Mistral-7B-Instruct (gratuit)
- **Interface React** moderne avec Tailwind CSS
- **Logging automatique** des interactions
- **Système de feedback** utilisateur
- **API RESTful** complète avec documentation Swagger
- **CORS configuré** pour frontend/backend séparés

### 🚀 Prochaines Étapes (à faire)

1. Utilisez l'agent quotidiennement
2. Donnez du feedback positif (10+ interactions)
3. Lancez le premier fine-tuning :
   ```powershell
   python scripts/train_model.py --base-data --user-data --epochs 3
   ```
4. Utilisez votre modèle personnalisé

---

## 🔧 Configuration

### Variables d'Environnement (.env)

```env
# Hugging Face (ACTIF)
HUGGINGFACE_API_KEY=hf_VOTRE_TOKEN_ICI
HF_TOKEN=hf_VOTRE_TOKEN_ICI
HUGGINGFACE_MODEL=mistralai/Mistral-7B-Instruct-v0.2

# Agent Mode
AGENT_MODE=production
USE_HUGGINGFACE=true
ENVIRONMENT=production
```

### Packages Installés

```
# Core
fastapi==0.115.6
uvicorn==0.34.0
langchain==0.3.12
langgraph==0.2.60

# Hugging Face
huggingface-hub==0.26.5
transformers==4.47.1

# Fine-Tuning
peft==0.13.2
datasets==3.2.0
accelerate==1.2.1
torch==2.5.1

# Frontend
React 18.3.1
TypeScript 5.7.2
Vite 6.0.3
Tailwind CSS 3.4.15
```

---

## 📂 Structure du Projet

```
uvci-ai-agent/
├── 📚 Documentation (9 guides MD)
│   ├── GUIDE_APPRENTISSAGE.md       ⭐ Guide apprentissage automatique
│   ├── GUIDE_HUGGINGFACE_COMPLET.md  
│   ├── DEMARRAGE_RAPIDE_REACT.md
│   └── ...
│
├── 🧠 Backend Python
│   ├── src/
│   │   ├── agent/
│   │   │   ├── huggingface_llm.py    # Wrapper Hugging Face
│   │   │   ├── finetuning.py         # Système de fine-tuning
│   │   │   └── core/agent.py         # Agent principal
│   │   ├── api/
│   │   │   ├── main.py               # FastAPI app
│   │   │   └── routes/
│   │   │       ├── chat.py           # Endpoint chat
│   │   │       └── feedback.py       # Endpoint feedback
│   │   ├── memory/
│   │   │   └── interaction_logger.py # Logging automatique
│   │   └── tools/                     # Outils académiques
│   │
│   ├── scripts/
│   │   └── train_model.py            # Script d'entraînement
│   │
│   └── data/
│       ├── uvci_academic_base.json   # Dataset de base (10 Q&A)
│       └── interactions/             # Logs auto-générés
│
├── ⚛️ Frontend React
│   ├── frontend/
│   │   ├── src/
│   │   │   ├── App.tsx               # Interface de chat
│   │   │   └── main.tsx
│   │   ├── package.json
│   │   └── vite.config.ts
│   │
│   └── interface/                     # Interface simple HTML
│
├── 📦 Configuration
│   ├── .env                           # Variables d'environnement
│   ├── requirements.txt               # Dépendances Python
│   ├── docker-compose.yml             # Docker (optionnel)
│   └── Dockerfile
│
└── 🚀 Scripts de démarrage
    ├── start_all.ps1                  # Démarre tout
    ├── start_api.ps1                  # API uniquement
    ├── start_frontend.ps1             # Frontend uniquement
    └── test_agent.ps1                 # Tests
```

---

## 🎓 Guide d'Utilisation Avancée

### 1. Utilisation Normale

```powershell
# Démarrer API + Frontend
.\start_all.ps1

# Ou séparément :
# Terminal 1
.\start_api.ps1

# Terminal 2
.\start_frontend.ps1
```

### 2. Vérifier les Statistiques

```powershell
# Via API
curl http://localhost:8001/api/stats

# Résultat
{
  "total_interactions": 15,
  "positive_feedback": 8,
  "negative_feedback": 1,
  "satisfaction_rate": 88.9,
  "training_ready": false  # Besoin de 10+ positifs
}
```

### 3. Fine-Tuning

**Prérequis** : 10+ interactions avec feedback positif

```powershell
# Avec dataset de base uniquement
python scripts/train_model.py --base-data --epochs 3

# Avec interactions utilisateur
python scripts/train_model.py --user-data --epochs 3

# Combiné (recommandé)
python scripts/train_model.py --base-data --user-data --epochs 3 --push-to-hub
```

**Durée** : 30-60 minutes sans GPU

**Résultat** : Modèle dans `models/uvci-academic-assistant/`

### 4. Utiliser le Modèle Fine-Tuné

```env
# Modifier .env
HUGGINGFACE_MODEL=models/uvci-academic-assistant

# Redémarrer l'API
python -m uvicorn src.api.main:app --reload --port 8001
```

---

## 🐛 Dépannage

### L'API ne démarre pas

```powershell
# Vérifier le port
netstat -ano | findstr :8001

# Tuer le processus
taskkill /PID <PID> /F

# Redémarrer
python -m uvicorn src.api.main:app --reload --port 8001
```

### Frontend ne se connecte pas

```powershell
# Vérifier que l'API est sur le bon port
curl http://localhost:8001/health

# Vérifier CORS dans src/api/main.py
# allow_origins=["*"] doit être présent
```

### Token Hugging Face invalide

```powershell
# Obtenir un nouveau token
# https://huggingface.co/settings/tokens

# Mettre à jour .env
HUGGINGFACE_API_KEY=hf_VOTRE_NOUVEAU_TOKEN
HF_TOKEN=hf_VOTRE_NOUVEAU_TOKEN

# Redémarrer l'API
```

### Erreur pendant le Fine-Tuning

```powershell
# Mémoire insuffisante
python scripts/train_model.py --base-data --batch-size 1

# Pas assez de données
# Collectez plus d'interactions avec feedback positif

# Vérifier CUDA (GPU)
python -c "import torch; print(torch.cuda.is_available())"
```

---

## 📈 Roadmap

### ✅ Phase 1 : Fondations (Complété)
- [x] Backend FastAPI
- [x] Frontend React
- [x] Intégration Hugging Face
- [x] Documentation complète

### ✅ Phase 2 : Apprentissage (Complété)
- [x] Logging automatique des interactions
- [x] Système de feedback
- [x] Module de fine-tuning
- [x] Dataset académique de base

### 🔄 Phase 3 : Amélioration (En cours)
- [ ] Collecter 50+ interactions réelles
- [ ] Premier fine-tuning avec données réelles
- [ ] Évaluation de performance
- [ ] Optimisation du dataset

### 🚀 Phase 4 : Production (Futur)
- [ ] Déploiement cloud (Railway/Render)
- [ ] CI/CD automatisé
- [ ] Monitoring et analytics
- [ ] Fine-tuning automatique mensuel

---

## 🤝 Contribution

Ce projet est développé pour l'UVCI. Pour contribuer :

1. Utilisez l'agent quotidiennement
2. Donnez du feedback honnête (👍/👎)
3. Signalez les bugs ou améliorations
4. Partagez vos cas d'usage

---

## 📜 Licence

Projet académique pour l'UVCI.

---

## 🎉 Remerciements

- **Hugging Face** pour l'API Inference gratuite
- **Mistral AI** pour le modèle Mistral-7B-Instruct
- **FastAPI** pour le framework backend
- **React** pour le framework frontend
- **LangChain** pour l'orchestration des LLMs

---

## 📞 Support

**Questions ?** Consultez la documentation :
- [GUIDE_APPRENTISSAGE.md](GUIDE_APPRENTISSAGE.md) - Guide complet
- [GUIDE_HUGGINGFACE_COMPLET.md](GUIDE_HUGGINGFACE_COMPLET.md) - Hugging Face
- API Docs : http://localhost:8001/docs

**Logs** : Consultez `data/interactions/` pour les interactions enregistrées

---

**Agent IA UVCI v2.0.0** - Avec Apprentissage Automatique 🚀  
*Propulsé par Hugging Face Mistral-7B-Instruct (gratuit)*
│   ├── METHODOLOGIE.md               ← Méthodologie de développement
│   ├── VISUAL_GUIDE.md               ← Diagrammes et visualisations
│   ├── ARCHITECTURE.md               ← Architecture détaillée
│   └── README.md                     ← Introduction
│
├── 📁 docs/                          ← Documentation détaillée
│   ├── QUICKSTART.md                 ← Démarrage rapide
│   └── DEVELOPMENT_PLAN.md           ← Roadmap 12 semaines
│
├── 📁 src/                           ← Code source
│   ├── agent/core/                   ← Cœur de l'agent
│   │   └── agent.py                  ← Logique principale de l'agent
│   ├── api/                          ← API REST
│   │   └── main.py                   ← Point d'entrée de l'API
│   ├── tools/                        ← Outils de l'agent
│   │   └── academic/                 ← Outils académiques
│   │       └── tools.py              ← Outils spécifiques
│   └── memory/                       ← Système de mémoire
│       └── memory.py                 ← Gestion de la mémoire
│
├── 📁 config/                        ← Configuration
│   └── settings.py                   ← Paramètres centralisés
│
├── 📁 scripts/                       ← Scripts utilitaires
│   └── test_manual.py                ← Tests interactifs
│
├── 📁 tests/                         ← Tests automatisés
│   ├── unit/                         ← Tests unitaires
│   └── integration/                  ← Tests d'intégration
│
├── 📄 Configuration
│   ├── .env.example                  ← Template de configuration
│   ├── requirements.txt              ← Dépendances Python
│   ├── docker-compose.yml            ← Configuration Docker
│   └── Dockerfile                    ← Image Docker
│
└── 📁 data/                          ← Données et embeddings
```

### 2. Contenu des Fichiers

#### 2.1 `README.md`
```markdown
# Agent IA UVCI

## Description
Ce projet vise à développer un agent IA autonome pour les universités africaines, permettant une personnalisation et une autonomie technologique.

## Installation
1. Clonez le dépôt
2. Installez les dépendances : `pip install -r requirements.txt`
3. Configurez le fichier `.env` à partir de `.env.example`
4. Lancez l'application : `docker-compose up`

## Documentation
Pour plus de détails, consultez le fichier [INDEX.md](INDEX.md).
```

#### 2.2 `PRESENTATION.md`
```markdown
# Présentation du Projet

## Objectif
Développer un agent IA autonome pour aider les étudiants et enseignants dans leurs tâches académiques.

## Fonctionnalités
- Répondre aux questions des étudiants
- Générer des exercices
- Automatiser la création de rapports
```

#### 2.3 `METHODOLOGIE.md`
(Contenu déjà fourni dans l'attachment)

#### 2.4 `QUICKSTART.md`
```markdown
# Démarrage Rapide

## Prérequis
- Python 3.8+
- Docker

## Installation
1. Clonez le dépôt
2. Installez les dépendances : `pip install -r requirements.txt`
3. Configurez le fichier `.env` à partir de `.env.example`

## Lancer l'application
```bash
docker-compose up
```

## Tester l'API
Accédez à `http://localhost:8000/docs` pour interagir avec l'API.
```

#### 2.5 `DEVELOPMENT_PLAN.md`
```markdown
# Plan de Développement

## Roadmap
- **Semaine 1**: Analyse des besoins et conception
- **Semaine 2**: Développement du cœur de l'agent
- **Semaine 3**: Intégration des outils
- **Semaine 4**: Tests et validation
- **Semaine 5**: Déploiement en production
```

### 3. Code Source

#### 3.1 `src/agent/core/agent.py`
```python
class Agent:
    def __init__(self):
        self.state = {}

    def process_request(self, request):
        # Logique pour traiter la demande
        pass

    def respond(self):
        # Logique pour générer une réponse
        pass
```

#### 3.2 `src/api/main.py`
```python
from fastapi import FastAPI
from agent.core.agent import Agent

app = FastAPI()
agent = Agent()

@app.post("/chat")
async def chat(message: str):
    response = agent.process_request(message)
    return {"response": response}
```

#### 3.3 `src/tools/academic/tools.py`
```python
def explain_concept(concept):
    # Logique pour expliquer un concept
    return f"Explication de {concept}"

def generate_exercises(topic):
    # Logique pour générer des exercices
    return f"Exercices sur {topic}"
```

### 4. Configuration

#### 4.1 `requirements.txt`
```
fastapi
uvicorn
langchain
```

#### 4.2 `.env.example`
```env
# Configuration de l'API
API_KEY=your_api_key_here
```

### 5. Tests

#### 5.1 `tests/unit/test_agent.py`
```python
import pytest
from src.agent.core.agent import Agent

def test_agent_initialization():
    agent = Agent()
    assert agent.state == {}
```

### 6. Documentation

#### 6.1 `docs/VISUAL_GUIDE.md`
```markdown
# Guide Visuel

## Architecture du Système
![Diagramme d'architecture](path/to/architecture_diagram.png)
```

### 7. Déploiement

#### 7.1 `docker-compose.yml`
```yaml
version: '3.8'
services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - API_KEY=${API_KEY}
```

### Conclusion

Ce projet d'agent IA est structuré pour faciliter le développement, la documentation et le déploiement. Chaque composant est clairement défini, et la méthodologie de développement est intégrée pour assurer un processus itératif et efficace. Vous pouvez maintenant commencer à développer et à étendre les fonctionnalités de l'agent IA UVCI.