# 🎓 Agent IA UVCI - Projet Complet

## 📖 Description

Agent IA intelligent pour aider les étudiants et enseignants de l'UVCI avec des questions académiques, la génération d'exercices et la recherche de ressources.

**Statut : ✅ FONCTIONNEL**

---

## 🎯 Fonctionnalités

✅ **Chat intelligent** avec réponses contextuelles  
✅ **Explication de concepts** académiques  
✅ **Génération d'exercices** adaptés au niveau  
✅ **Recherche de ressources** d'apprentissage  
✅ **Interface React moderne** et responsive  
✅ **API REST FastAPI** documentée  
✅ **Support multi-LLM** (Hugging Face, Anthropic, OpenAI)

---

## 🏗️ Architecture

```
uvci-ai-agent/
├── src/
│   ├── api/              # API FastAPI Backend
│   ├── agent/            # Agent LangGraph avec LLM
│   ├── tools/            # Outils académiques
│   └── memory/           # Gestion de la mémoire
├── frontend/             # Interface React/TypeScript
├── tests/                # Tests unitaires et d'intégration
├── docs/                 # Documentation complète
└── scripts/              # Scripts d'automatisation
```

---

## 🚀 Démarrage Rapide

### Prérequis

- Python 3.13+
- Node.js 18+
- PowerShell (Windows)

### Installation

```powershell
# 1. Cloner le projet
cd "c:\Users\USER\Documents\Mes projets\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent"

# 2. Installer les dépendances Python
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 3. Installer les dépendances Node.js
cd frontend
npm install
cd ..
```

### Lancer le projet

**Option 1 : Script automatique (RECOMMANDÉ)**

```powershell
.\start_all.ps1
```

**Option 2 : Lancement manuel**

Terminal 1 - API:
```powershell
venv\Scripts\activate
uvicorn src.api.main:app --host 0.0.0.0 --port 8001
```

Terminal 2  - Frontend:
```powershell
cd frontend
npm run dev
```

### Accéder à l'application

- 🖥️ **Interface utilisateur** : http://localhost:3001
- 📡 **API Backend** : http://localhost:8001
- 📚 **Documentation API** : http://localhost:8001/docs

---

## 🤖 Configuration du LLM

### Mode Démo (Par défaut - ACTIF)

Le projet démarre en **mode démo** avec des réponses simulées intelligentes.  
Aucune configuration requise, fonctionne immédiatement.

✅ **Avantages:**
- Démarrage instantané
- Pas de coût
- Réponses rapides
- Idéal pour tester l'interface

❌ **Limites:**
- Réponses pré-programmées (pas de vraie IA)

### Hugging Face (GRATUIT & RECOMMANDÉ)

Pour activer une **vraie IA gratuite et illimitée** :

📖 **Guide complet** : [GUIDE_HUGGINGFACE_COMPLET.md](GUIDE_HUGGINGFACE_COMPLET.md)

**Résumé rapide (5 minutes) :**

1. Créer un compte sur https://huggingface.co/join
2. Générer un token d'API (gratuit)
3. Créer un fichier `.env` :
```bash
HUGGINGFACE_API_KEY=hf_VOTRE_TOKEN
```
4. Modifier `src/api/main.py` ligne 48 :
```python
agent = create_agent(demo_mode=False, use_huggingface=True)
```
5. Relancer l'API

✅ **Avantages:**
- **GRATUIT** et illimité
- Vraie IA (Mistral-7B, excellent pour le français)
- Pas de limite de tokens
- Qualité professionnelle

### Anthropic Claude ou OpenAI GPT-4 (Payant)

Pour une qualité maximale (si vous avez un budget) :

```bash
# Dans .env
ANTHROPIC_API_KEY=votre_clé
# OU
OPENAI_API_KEY=votre_clé
```

L'agent essaiera automatiquement : **Hugging Face → Anthropic → OpenAI → Démo**

---

## 📁 Fichiers Importants

| Fichier | Description |
|---------|-------------|
| `GUIDE_HUGGINGFACE_COMPLET.md` | **📖 Guide complet** pour activer Hugging Face (IA gratuite) |
| `DEMARRAGE_RAPIDE.md` | Démarrage rapide du projet |
| `ARCHITECTURE.md` | Architecture détaillée du système |
| `HUGGINGFACE_INTEGRATION.md` | Documentation technique Hugging Face |
| `start_all.ps1` | **🚀 Script de lancement** automatique |
| `test_api_quick.py` | Test rapide de l'API |

---

## 🧪 Tests

### Test de l'API

```powershell
python test_api_quick.py
```

**Résultat attendu :**
```
✅ API répond! Status: 200
💬 Test du chat...
✅ Chat fonctionne!
```

### Test de l'interface

1. Ouvrir http://localhost:3001
2. Taper "Bonjour"
3. Vérifier que l'agent répond

---

## 🛠️ Technologies Utilisées

### Backend
- **FastAPI** 0.115.6 - API REST moderne
- **LangGraph** 0.2.60 - Orchestration de l'agent
- **LangChain** - Framework LLM
- **Hugging Face** - Modèles LLM gratuits
- **Python** 3.13

### Frontend
- **React** 18.3.1 - Interface utilisateur
- **TypeScript** 5.7.2 - Typage statique
- **Vite** 6.0.3 - Build tool rapide
- **Tailwind CSS** 3.4.15 - Styling moderne
- **Axios** 1.7.7 - Requêtes HTTP

---

## 📊 État Actuel du Projet

| Composant | Statut | Détails |
|-----------|--------|---------|
| **API Backend** | ✅ Fonctionnel | Port 8001, mode démo actif |
| **Frontend React** | ✅ Fonctionnel | Port 3001, design moderne |
| **Chat** | ✅ Fonctionnel | Réponses instantanées (mode démo) |
| **Hugging Face** | ⏳ À configurer | Guide complet fourni (5 min) |
| **Outils** | ✅ Implémentés | Explications, exercices, recherche |
| **Documentation** | ✅ Complète | 8 fichiers MD détaillés |
| **Tests** | ✅ Fonctionnels | API testée, frontend testé |

---

## 🎓 Exemples d'Utilisation

### Questions académiques

```
❓ "Explique-moi ce qu'est un réseau de neurones"
🤖 Réponse détaillée avec schéma conceptuel

❓ "Génère 3 exercices Python niveau facile"
🤖 3 exercices avec énoncés et solutions

❓ "Recherche des cours sur l'IA"
🤖 Liste de ressources académiques
```

---

## 🐛 Dépannage

### Problème : API ne démarre pas

**Solution :**
```powershell
# Vérifier que le venv est activé
venv\Scripts\activate

# Réinstaller les dépendances
pip install -r requirements.txt
```

### Problème : Frontend ne démarre pas

**Solution :**
```powershell
cd frontend
rm -rf node_modules package-lock.json
npm install
npm run dev
```

### Problème : Chat ne répond pas

**Vérifications :**
1. API lancée sur port 8001 ✓
2. Frontend sur port 3001 ✓
3. Pas d'erreur CORS dans la console (F12) ✓
4. Tester avec `python test_api_quick.py` ✓

---

## 📚 Documentation omplète

| Document | Description |
|----------|-------------|
| [GUIDE_HUGGINGFACE_COMPLET.md](GUIDE_HUGGINGFACE_COMPLET.md) | **⭐ Guide pour activer l'IA gratuite** |
| [DEMARRAGE_RAPIDE.md](DEMARRAGE_RAPIDE.md) | Installation et premier lancement |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Architecture technique détaillée |
| [HUGGINGFACE_INTEGRATION.md](HUGGINGFACE_INTEGRATION.md) | Documentation Hugging Face |
| [INTERFACE_REACT.md](INTERFACE_REACT.md) | Documentation du frontend React |
| [DEVELOPMENT_PLAN.md](docs/DEVELOPMENT_PLAN.md) | Plan de développement |

---

## 🎯 Prochaines Étapes Recommandées

### 1. Activer Hugging Face (5 minutes)

👉 Suivez [GUIDE_HUGGINGFACE_COMPLET.md](GUIDE_HUGGINGFACE_COMPLET.md)

**Pourquoi ?**
- IA réelle **GRATUITE** et illimitée
- Réponses de qualité professionnelle
- Pas de coût, pas de limite

### 2. Tester toutes les fonctionnalités

- Explication de concepts
- Génération d'exercices
- Recherche de ressources
- Chat conversationnel

### 3. Personnaliser (optionnel)

- Changer le modèle Hugging Face
- Ajouter des outils personnalisés
- Modifier le design React
- Déployer en production

---

## 📞 Support

**En cas de problème :**

1. Consultez la documentation dans `docs/`
2. Vérifiez les logs de l'API (terminal backend)
3. Vérifiez la console du navigateur (F12)
4. Testez avec `python test_api_quick.py`

---

## 🏁 Résumé

✅ **Projet Agent IA UVCI : COMPLET et FONCTIONNEL**

- ✅ Backend API opérationnel
- ✅ Frontend React professionnel
- ✅ Chat fonctionnel (mode démo)
- ✅ Documentation complète
- ⏳ Hugging Face prêt à activer (5 min)

🎯 **Pour passer en production avec IA réelle :**

Suivez [GUIDE_HUGGINGFACE_COMPLET.md](GUIDE_HUGGINGFACE_COMPLET.md) (temps: 5 minutes)

---

## 🎉 Félicitations !

Votre Agent IA UVCI est **prêt** à aider les étudiants avec :
- 🧠 Explications intelligentes
- 📝 Exercices personnalisés  
- 📚 Ressources académiques
- 💬 Chat conversationnel

**Bon développement !** 🚀

---

**Développé pour l'UVCI** 🎓 | **Propulsé par Hugging Face** 🤗 | **Open Source** ⭐
