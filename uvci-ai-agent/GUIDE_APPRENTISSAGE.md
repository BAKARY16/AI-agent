# 🎓 Guide Complet : Apprentissage Automatique & Fine-Tuning

## 📋 Table des Matières

1. [Vue d'ensemble](#vue-densemble)
2. [Architecture d'apprentissage](#architecture-dapprentissage)
3. [Utilisation quotidienne](#utilisation-quotidienne)
4. [Fine-tuning du modèle](#fine-tuning-du-modèle)
5. [Améliorat continue](#amélioration-continue)
6. [Dépannage](#dépannage)

---

## 🎯 Vue d'ensemble

Votre agent IA UVCI possède maintenant **3 niveaux d'intelligence** :

### Niveau 1 : Inference (Actif maintenant)
✅ Utilise Mistral-7B-Instruct via Hugging Face API  
✅ Répond aux questions académiques  
✅ **GRATUIT** et sans limite  

### Niveau 2 : Collecte de données (Automatique)
🔄 Enregistre toutes les interactions  
🔄 Capture le feedback utilisateur  
🔄 Construit un dataset personnalisé UVCI  

### Niveau 3 : Fine-Tuning (Manuel)
🚀 Entraîne un modèle spécialisé pour l'UVCI  
🚀 Apprend du domaine académique spécifique  
🚀 S'améliore avec les interactions réelles  

---

## 🏗️ Architecture d'apprentissage

```
┌─────────────────────────────────────────────────────────┐
│                    UTILISATEUR                          │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ Question
                 ▼
┌─────────────────────────────────────────────────────────┐
│              AGENT IA (FastAPI)                         │
│  ┌─────────────────────────────────────────────────┐   │
│  │  1. Mistral-7B-Instruct (Hugging Face API)     │   │
│  │     ↓ Génère la réponse                        │   │
│  │  2. InteractionLogger                          │   │
│  │     ↓ Enregistre : question + réponse + time   │   │
│  └─────────────────────────────────────────────────┘   │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ Réponse
                 ▼
┌─────────────────────────────────────────────────────────┐
│              UTILISATEUR                                │
│  ┌─────────────────────────────────────────────────┐   │
│  │  👍 Feedback positif → training_dataset.jsonl  │   │
│  │  👎 Feedback négatif → pour amélioration       │   │
│  └─────────────────────────────────────────────────┘   │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ Après 10+ feedbacks positifs
                 ▼
┌─────────────────────────────────────────────────────────┐
│         FINE-TUNING (scripts/train_model.py)            │
│  ┌─────────────────────────────────────────────────┐   │
│  │  1. Charge dataset de base (~10 exemples)      │   │
│  │  2. Charge interactions utilisateur            │   │
│  │  3. Fine-tune avec LoRA (efficient)            │   │
│  │  4. Sauvegarde modèle personnalisé             │   │
│  └─────────────────────────────────────────────────┘   │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ Modèle amélioré
                 ▼
┌─────────────────────────────────────────────────────────┐
│      MODÈLE UVCI PERSONNALISÉ                           │
│  Connaît mieux :                                        │
│  - Terminologie académique UVCI                         │
│  - Style de réponse préféré                            │
│  - Domaines d'expertise spécifiques                    │
└─────────────────────────────────────────────────────────┘
```

---

## 💼 Utilisation Quotidienne

### 1. Démarrage du Système

```powershell
# Terminal 1 : API Backend
cd c:\Users\USER\Documents\"Mes projets"\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent
.\venv\Scripts\activate
python -m uvicorn src.api.main:app --reload --port 8001

# Terminal 2 : Frontend React
cd frontend
npm run dev

# Accès : http://localhost:3001
```

### 2. Interaction Normale

L'agent fonctionne **automatiquement** :

- ✅ Répond aux questions
- ✅ Enregistre chaque conversation
- ✅ Collecte les feedbacks
- ✅ Construit le dataset

**Vous n'avez rien à faire !** 😊

### 3. Donner du Feedback

Pour améliorer l'agent, cliquez sur :

- **👍 Pouce vers le haut** : Excellente réponse → Ajoutée au dataset d'entraînement
- **👎 Pouce vers le bas** : Réponse à améliorer → Notée pour analyse

**Important :** Plus vous donnez de feedback positif, plus le modèle s'améliore !

### 4. Vérifier les Statistiques

```powershell
# Via l'API
curl http://localhost:8001/api/stats

# Réponse :
{
  "total_interactions": 42,
  "positive_feedback": 15,
  "negative_feedback": 3,
  "satisfaction_rate": 83.3,
  "training_ready": true   # ← Prêt pour fine-tuning !
}
```

---

## 🏋️ Fine-Tuning du Modèle

### Quand faire un fine-tuning ?

✅ Vous avez **10+ interactions** avec feedback positif  
✅ L'agent répond bien mais pourrait être plus spécialisé  
✅ Vous voulez un modèle **personnalisé UVCI**  

### Option 1 : Avec le Dataset de Base Uniquement

```powershell
python scripts/train_model.py --base-data --epochs 3
```

📊 **Dataset de base** : 10 conversations académiques pré-écrites  
⏱️ **Durée** : 30-60 minutes (sans GPU)  
💾 **Résultat** : Modèle spécialisé académique  

### Option 2 : Avec Interactions Utilisateur Uniquement

```powershell
python scripts/train_model.py --user-data --epochs 3
```

📊 **Source** : Vos vraies conversations  
✅ **Avantage** : Apprend votre style spécifique  
⚠️ **Minimum** : 10 interactions avec feedback positif  

### Option 3 : Combiné (Recommandé)

```powershell
python scripts/train_model.py --base-data --user-data --epochs 3 --push-to-hub
```

📊 **Dataset** : Base académique + vos interactions  
🚀 **Publier** : Sur Hugging Face Hub (optionnel)  
✅ **Meilleur résultat** : Équilibre théorie + pratique  

### Paramètres Avancés

```powershell
python scripts/train_model.py \
  --base-data \
  --user-data \
  --epochs 5 \                    # Plus d'époques = meilleur apprentissage
  --batch-size 2 \                # Réduire si mémoire insuffisante
  --model "mistralai/Mistral-7B-Instruct-v0.2" \
  --output-name "uvci-assistant-v1" \
  --push-to-hub                    # Publier sur Hugging Face
```

### Utiliser le Modèle Fine-Tuné

1. **Après l'entraînement**, le modèle est sauvegardé dans `models/uvci-academic-assistant/`

2. **Mettre à jour `.env`** :

```env
# Option 1 : Modèle local
HUGGINGFACE_MODEL=models/uvci-academic-assistant

# Option 2 : Modèle publié sur Hub
HUGGINGFACE_MODEL=VotreNom/uvci-assistant-v1
```

3. **Redémarrer l'API** :

```powershell
# Ctrl+C pour arrêter, puis :
python -m uvicorn src.api.main:app --reload --port 8001
```

---

## 🔄 Amélioration Continue

### Cycle d'Amélioration Recommandé

```
Semaine 1-2 : Utilisation normale
  ↓ Collecter 20-30 interactions
  
Semaine 3 : Premier fine-tuning
  ↓ python scripts/train_model.py --base-data --user-data
  
Semaine 4-6 : Utiliser le modèle fine-tuné
  ↓ Collecter plus de données
  
Semaine 7 : Deuxième fine-tuning
  ↓ Inclure les nouvelles interactions
  
... Répéter le cycle
```

### Bonnes Pratiques

✅ **Donnez du feedback** régulièrement  
✅ **Variez les questions** pour enrichir le dataset  
✅ **Fine-tunez tous les mois** pour intégrer les nouvelles données  
✅ **Gardez le dataset de base** pour la stabilité  
✅ **Testez avant de publier** sur Hugging Face Hub  

### Nettoyage Automatique

Le système nettoie automatiquement les anciens logs :

```python
# Dans interaction_logger.py
logger.cleanup_old_logs(days_to_keep=30)  # Garde 30 jours
```

---

## 📊 Structure des Données

### Fichiers Générés

```
data/
├── uvci_academic_base.json          # Dataset de base (10 Q&A académiques)
├── interactions/                     # Logs automatiques
│   ├── interactions_20250206.jsonl  # Log journalier
│   ├── training_dataset.jsonl       # Feedbacks positifs uniquement
│   └── stats.json                   # Statistiques d'utilisation
└── embeddings/                       # (Pour recherche sémantique future)

models/
└── uvci-academic-assistant/         # Modèle fine-tuné
    ├── adapter_config.json          # Configuration LoRA
    ├── adapter_model.bin            # Poids du modèle
    └── tokenizer/                   # Tokenizer
```

### Format des Interactions

**interactions_YYYYMMDD.jsonl** :
```json
{
  "timestamp": "2025-02-06T14:30:00",
  "user_message": "Qu'est-ce qu'un réseau de neurones ?",
  "agent_response": "Un réseau de neurones est...",
  "feedback": "positive",
  "metadata": {
    "model": "mistral-7b",
    "latency_ms": 1234,
    "session_id": "20250206_14"
  }
}
```

**training_dataset.jsonl** (feedbacks positifs) :
```json
{
  "question": "Explique la régression linéaire",
  "answer": "La régression linéaire est...",
  "added_at": "2025-02-06T14:35:00",
  "source": "user_feedback"
}
```

---

## 🐛 Dépannage

### Problème : "Pas assez de données pour fine-tuning"

**Cause** : Moins de 10 interactions avec feedback positif

**Solution** :
```powershell
# 1. Vérifier les stats
curl http://localhost:8001/api/stats

# 2. Si positive_feedback < 10, utilisez le dataset de base
python scripts/train_model.py --base-data --epochs 3

# 3. Continuez à utiliser l'agent et donnez du feedback
```

### Problème : "Mémoire insuffisante pendant l'entraînement"

**Cause** : GPU/RAM limitée

**Solution** :
```powershell
# Réduire le batch size
python scripts/train_model.py --base-data --batch-size 1
```

### Problème : "Token Hugging Face invalide"

**Cause** : Token dans .env incorrect

**Solution** :
```powershell
# 1. Vérifier le token
cat .env | Select-String "HUGGINGFACE"

# 2. Obtenir un nouveau token
# https://huggingface.co/settings/tokens

# 3. Mettre à jour .env
# HUGGINGFACE_API_KEY=hf_votre_nouveau_token
```

### Problème : "Logs d'interactions vides"

**Cause** : Routes API non utilisées

**Solution** :
```powershell
# L'interface React doit utiliser /api/chat et /api/feedback
# Vérifier le frontend :
cat frontend/src/App.tsx | Select-String "/api/"
```

---

## 🎯 Checklist de Démarrage

Pour activer l'apprentissage automatique complet :

- [x] ✅ Token Hugging Face configuré (`.env`)
- [x] ✅ API redémarrée avec Hugging Face activé
- [x] ✅ Routes `/api/chat` et `/api/feedback` actives
- [x] ✅ Packages installés (peft, datasets, accelerate, torch)
- [x] ✅ Dataset de base créé (`data/uvci_academic_base.json`)
- [x] ✅ InteractionLogger configuré
- [ ] 🔄 Utilisez l'agent et donnez du feedback (10+ interactions)
- [ ] 🚀 Premier fine-tuning (`python scripts/train_model.py --base-data`)

---

## 📚 Ressources Supplémentaires

### Documentation Technique

- **LoRA (Low-Rank Adaptation)** : Méthode efficace de fine-tuning
  - 📄 [Paper original](https://arxiv.org/abs/2106.09685)
  - 💡 Modifie seulement ~0.1% des paramètres
  - ⚡ 10x plus rapide et économise 90% de mémoire

- **PEFT (Parameter-Efficient Fine-Tuning)** : Framework Hugging Face
  - 🔗 [Documentation PEFT](https://huggingface.co/docs/peft)
  - 🛠️ Implémente LoRA, Prefix Tuning, etc.

- **4-bit Quantization** : Réduction de la mémoire
  - 📦 [BitsAndBytes](https://github.com/TimDettmers/bitsandbytes)
  - 💾 Charge un modèle 7B avec 4-5 GB au lieu de 14 GB

### Commandes Utiles

```powershell
# Voir les logs d'interaction
Get-Content data/interactions/interactions_*.jsonl | ConvertFrom-Json

# Compter les feedbacks positifs
(Get-Content data/interactions/training_dataset.jsonl).Count

# Tester le modèle fine-tuné
python -c "from transformers import pipeline; \
  gen = pipeline('text-generation', model='models/uvci-academic-assistant'); \
  print(gen('Qu\'est-ce qu\'un réseau de neurones ?'))"

# Publier sur Hugging Face Hub
huggingface-cli login
huggingface-cli upload uvci-academic-assistant models/uvci-academic-assistant/
```

---

## 🎉 Félicitations !

Vous avez maintenant un système complet d'**apprentissage automatique** pour votre agent IA :

✅ **Inference** → Répond aux questions (Mistral-7B gratuit)  
✅ **Collecte** → Enregistre automatiquement les interactions  
✅ **Fine-Tuning** → Crée un modèle spécialisé UVCI  
✅ **Amélioration continue** → S'améliore avec chaque utilisation  

**Prochaine étape** : Utilisez l'agent quotidiennement et lancez votre premier fine-tuning après 10-20 interactions ! 🚀

---

**Support** : Pour toute question, consultez les logs dans `data/interactions/` ou les documentations Hugging Face.
