# UVCI AI Academic Assistant 🎓

Assistant IA académique intelligent pour l'Université Virtuelle de Côte d'Ivoire (UVCI)

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-green.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

## 🌟 Fonctionnalités

- 💬 **Chat Intelligent** : Conversations académiques en français avec IA
- 🤖 **Modèles Hugging Face** : Llama-3.1-8B, Mistral-7B avec fallback intelligent
- 📊 **Analytics** : Suivi des interactions et statistiques détaillées
- 👍 **Système de Feedback** : Apprentissage continu basé sur les retours utilisateurs
- 🔄 **API RESTful** : Architecture propre et professionnelle
- 🎯 **Mode Démo** : Fonctionne même sans API key

## 🏗️ Architecture

```
Server/
├── app/
│   ├── api/
│   │   ├── routes/
│   │   │   ├── chat.py          # Endpoint de chat
│   │   │   ├── feedback.py      # Endpoints feedback/stats
│   │   │   └── health.py        # Health check
│   │   └── __init__.py
│   ├── core/
│   │   └── config.py            # Configuration centralisée
│   ├── models/
│   │   └── schemas.py           # Modèles Pydantic
│   ├── services/
│   │   ├── ai_service.py        # Service Hugging Face
│   │   └── logger_service.py    # Logging des interactions
│   ├── utils/
│   │   └── logging_config.py    # Configuration des logs
│   └── main.py                  # Application FastAPI
├── data/
│   └── interactions/            # Données d'interactions
├── logs/                        # Logs applicatifs
├── .env.example                 # Template de configuration
├── requirements.txt             # Dépendances Python
└── README.md                    # Cette documentation
```

## 🚀 Installation

### Prérequis

- Python 3.9+
- pip
- Node.js (pour le frontend)

### 1. Cloner le projet

```bash
git clone <repository-url>
cd Ai-agent
```

### 2. Configuration du Backend

```bash
cd Server

# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement (Windows)
venv\Scripts\activate

# Activer l'environnement (Linux/Mac)
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

### 3. Configuration de l'environnement

```bash
# Copier le fichier d'exemple
cp .env.example .env

# Éditer .env et ajouter votre clé API Hugging Face
# Obtenir une clé : https://huggingface.co/settings/tokens
```

**Fichier `.env` minimal :**

```env
HUGGINGFACE_API_KEY=hf_votre_cle_api_ici
PRIMARY_MODEL=meta-llama/Llama-3.1-8B-Instruct
```

### 4. Lancer le serveur

```bash
# Depuis le dossier Server/
python -m uvicorn app.main:app --host 0.0.0.0 --port 8001 --reload
```

Le serveur démarre sur `http://localhost:8001`

### 5. Configuration du Frontend

```bash
cd ../frontend

# Installer les dépendances
npm install

# Lancer le serveur de développement
npm run dev
```

Le frontend démarre sur `http://localhost:5173`

## 📡 API Endpoints

### Chat

**POST** `/api/chat`

Envoyer un message et recevoir une réponse de l'IA.

```json
// Request
{
  "message": "Expliquez-moi la photosynthèse",
  "conversation_id": "conv_abc123" // optionnel
}

// Response
{
  "response": "La photosynthèse est...",
  "conversation_id": "conv_abc123",
  "model_used": "meta-llama/Llama-3.1-8B-Instruct",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Feedback

**POST** `/api/feedback`

Soumettre un feedback positif ou négatif.

```json
// Request
{
  "conversation_id": "conv_abc123",
  "message_id": "msg_xyz789",
  "feedback_type": "positive",
  "comment": "Très bonne explication !"
}

// Response
{
  "success": true,
  "message": "Feedback 'positive' recorded successfully"
}
```

### Statistiques

**GET** `/api/stats`

Obtenir les statistiques d'utilisation.

```json
// Response
{
  "total_conversations": 150,
  "total_messages": 450,
  "positive_feedback": 120,
  "negative_feedback": 15,
  "satisfaction_rate": 0.89,
  "models_usage": {
    "meta-llama/Llama-3.1-8B-Instruct": 300
  }
}
```

### Health Check

**GET** `/api/health`

Vérifier l'état du service.

```json
// Response
{
  "status": "healthy",
  "version": "1.0.0",
  "model_status": {
    "primary": true,
    "fallback": true,
    "demo": true
  },
  "timestamp": "2024-01-15T10:30:00Z"
}
```

## 🤖 Modèles Supportés

### Modèles Principaux (recommandés)

1. **meta-llama/Llama-3.1-8B-Instruct** ⭐ MEILLEUR CHOIX
   - 8B paramètres
   - Excellent pour le français
   - Très populaire (5.6M téléchargements)

2. **mistralai/Mistral-7B-Instruct-v0.2**
   - 7B paramètres
   - Optimisé pour le français
   - Rapide et efficace

3. **meta-llama/Llama-3.2-3B-Instruct**
   - 3B paramètres
   - Option légère
   - Bonne pour démarrage rapide

### Configuration du modèle

Modifier dans `.env` :

```env
PRIMARY_MODEL=meta-llama/Llama-3.1-8B-Instruct
FALLBACK_MODEL=mistralai/Mistral-7B-Instruct-v0.2
LIGHTWEIGHT_MODEL=meta-llama/Llama-3.2-3B-Instruct
```

## 🔧 Configuration Avancée

### Paramètres du modèle

```env
MAX_NEW_TOKENS=512              # Longueur max de réponse
TEMPERATURE=0.7                 # Créativité (0.0-1.0)
TOP_P=0.9                       # Nucleus sampling
REPETITION_PENALTY=1.1          # Pénalité de répétition
```

### Logging

```env
LOG_LEVEL=INFO                  # DEBUG, INFO, WARNING, ERROR
LOG_DIR=Server/logs             # Répertoire des logs
```

### Mode Démo

Pour tester sans clé API :

```env
DEMO_MODE=true
```

Le système utilisera des réponses pré-programmées intelligentes.

## 📊 Données et Apprentissage

### Stockage des interactions

Les conversations sont automatiquement sauvegardées dans `Server/data/interactions/` :

- `interactions_YYYY-MM-DD.jsonl` : Interactions quotidiennes
- `feedback.jsonl` : Feedbacks utilisateurs
- `training_dataset.jsonl` : Dataset d'entraînement (feedbacks positifs)
- `stats.json` : Statistiques globales

### Format des données

```jsonl
{"conversation_id": "conv_123", "user_message": "...", "ai_response": "...", "model_used": "...", "timestamp": "..."}
```

## 🧪 Tests

```bash
# Installer les dépendances de test
pip install pytest pytest-asyncio

# Lancer les tests
pytest
```

## 🚢 Déploiement

### Docker (recommandé)

```dockerfile
# TODO: Ajouter Dockerfile
```

### Services Cloud

- **Railway** : Déploiement simple avec Git
- **Render** : Free tier disponible
- **Heroku** : Support Python natif
- **AWS/GCP/Azure** : Pour production à grande échelle

## 📝 Développement

### Ajouter une nouvelle route

1. Créer un fichier dans `app/api/routes/`
2. Définir les schémas dans `app/models/schemas.py`
3. Enregistrer le router dans `app/main.py`

### Ajouter un nouveau service

1. Créer un fichier dans `app/services/`
2. Implémenter la logique métier
3. Importer dans les routes nécessaires

## 🤝 Contribution

Les contributions sont bienvenues !

1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📄 Licence

MIT License - voir le fichier `LICENSE` pour plus de détails.

## 🙏 Remerciements

- **Hugging Face** pour les modèles et l'API gratuite
- **FastAPI** pour le framework moderne
- **Meta AI** & **Mistral AI** pour les modèles open-source
- **UVCI** pour le projet académique

## 📞 Support

Pour toute question ou problème :

- 📧 Email : support@uvci-ai.com
- 🐛 Issues : [GitHub Issues](./issues)
- 📖 Documentation : [Wiki](./wiki)

---

**Fait avec ❤️ pour l'UVCI** 🎓
