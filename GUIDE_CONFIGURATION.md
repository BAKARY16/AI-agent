# 🎯 GUIDE DE CONFIGURATION - UVCI AI Assistant

Ce guide vous explique exactement quoi faire pour finaliser et utiliser votre projet.

## 📁 Structure Actuelle du Projet

```
Ai-agent/
├── Server/                    # ✅ Backend Python (TERMINÉ)
│   ├── app/                  # Code source
│   ├── .env                  # Configuration (à configurer)
│   ├── requirements.txt      # Dépendances (installées)
│   └── run.py               # Script de démarrage
│
├── uvci-ai-agent/            # 🔧 Frontend React (À NETTOYER)
│   ├── frontend/            # ✅ Code React (prêt)
│   ├── start_frontend.ps1   # ✅ Script démarrage (prêt)
│   ├── NETTOYER.ps1         # ⚠️  À EXÉCUTER
│   └── README_NOUVEAU.md    # Nouvelle doc
│
└── GUIDE_CONFIGURATION.md   # ← Ce fichier
```

---

## 🚀 ÉTAPES À SUIVRE (Dans l'ordre)

### Étape 1️⃣ : Nettoyer uvci-ai-agent (Obligatoire)

**Action : Supprimer les fichiers backend Python de uvci-ai-agent**

```powershell
# Ouvrir PowerShell dans :
cd "c:\Users\USER\Documents\Mes projets\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent"

# Exécuter le script de nettoyage :
.\NETTOYER.ps1
```

**Ce script va :**
- ✅ Supprimer requirements.txt, Dockerfile, docker-compose.yml
- ✅ Supprimer les fichiers Python (.py)
- ✅ Supprimer le dossier venv/
- ✅ Supprimer les documentations redondantes (.md)
- ✅ Garder uniquement frontend/ et start_frontend.ps1

---

### Étape 2️⃣ : Obtenir une Clé API Hugging Face (Gratuit - Optionnel)

**Le projet fonctionne en mode DEMO sans clé API.**
Pour utiliser les **vrais modèles IA**, suivez ces étapes :

1. **Créer un compte gratuit**
   👉 https://huggingface.co/join

2. **Obtenir un token**
   👉 https://huggingface.co/settings/tokens
   - Cliquer sur "New token"
   - Nom : `UVCI-AI-Assistant`
   - Type : **Read** (suffisant)
   - Copier le token (commence par `hf_...`)

3. **Configurer dans Server/.env**
   Ouvrir : `Server/.env`

   Remplacer :
   ```env
   HUGGINGFACE_API_KEY=
   DEMO_MODE=true
   ```

   Par :
   ```env
   HUGGINGFACE_API_KEY=hf_votre_token_ici
   DEMO_MODE=false
   ```

---

### Étape 3️⃣ : Démarrer le Backend (Server)

**Terminal 1 :**

```bash
cd Server
python run.py
```

**Vous devriez voir :**
```
🚀 Starting UVCI AI Assistant Server...
📡 Server will start on: http://localhost:8001
📖 API docs will be available at: http://localhost:8001/docs
```

**Vérification :**
Ouvrir dans le navigateur : http://localhost:8001/docs

✅ Si ça fonctionne : Page Swagger UI s'affiche
❌ Si erreur : Vérifier que le port 8001 est libre

---

### Étape 4️⃣ : Démarrer le Frontend (uvci-ai-agent)

**Terminal 2 (nouveau terminal) :**

```powershell
cd uvci-ai-agent
.\start_frontend.ps1
```

**Vous devriez voir :**
```
✅ Backend actif sur http://localhost:8001
🚀 Démarrage du serveur de développement Vite...
👉 http://localhost:5173
```

**Vérification :**
Ouvrir dans le navigateur : http://localhost:5173

✅ Si ça fonctionne : Interface de chat s'affiche
❌ Si erreur : Vérifier que le Backend est démarré

---

### Étape 5️⃣ : Tester la Connexion

1. **Ouvrir l'interface** : http://localhost:5173

2. **Taper une question** dans le chat :
   ```
   Expliquez-moi la photosynthèse
   ```

3. **Attendre la réponse**
   - Mode DEMO : Réponse pré-programmée instantanée
   - Avec API key : Réponse du modèle Llama-3.1-8B (peut prendre 5-15 secondes)

4. **Vérifier les logs**
   - Backend (Terminal 1) : Logs de requête
   - Frontend (Terminal 2) : Aucun erreur

✅ **Si tout fonctionne** : Félicitations ! Le projet est opérationnel.

---

## 🛠️ Configuration Avancée (Optionnel)

### Changer de Modèle IA

Éditer `Server/.env` :

```env
# Modèles disponibles gratuitement sur Hugging Face :

# Option 1 : Llama 3.1 (Recommandé - Meilleur)
PRIMARY_MODEL=meta-llama/Llama-3.1-8B-Instruct

# Option 2 : Mistral (Bon pour français)
PRIMARY_MODEL=mistralai/Mistral-7B-Instruct-v0.2

# Option 3 : Llama 3.2 (Léger, rapide)
PRIMARY_MODEL=meta-llama/Llama-3.2-3B-Instruct
```

### Modifier les Paramètres du Modèle

```env
MAX_NEW_TOKENS=512          # Longueur max réponse (256-2048)
TEMPERATURE=0.7             # Créativité (0.1-1.0)
TOP_P=0.9                   # Diversité (0.1-1.0)
REPETITION_PENALTY=1.1      # Anti-répétition (1.0-1.5)
```

### Changer le Port du Frontend

Éditer `uvci-ai-agent/frontend/vite.config.ts` :

```typescript
export default defineConfig({
  server: {
    port: 5173,  // Changer ici
  }
})
```

Puis mettre à jour `Server/.env` :

```env
CORS_ORIGINS=["http://localhost:NOUVEAU_PORT", "http://localhost:3000"]
```

---

## 🧪 Tester l'API Directement

**Option 1 : Via le navigateur**
http://localhost:8001/docs (Swagger UI interactif)

**Option 2 : Via script Python**

```bash
cd Server
python test_api.py
```

**Option 3 : Via curl**

```bash
curl -X POST "http://localhost:8001/api/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "Bonjour"}'
```

---

## 🐛 Résolution de Problèmes

### Erreur : "Port 8001 already in use"

```powershell
# Windows
netstat -ano | findstr :8001
taskkill /PID <numero_PID> /F
```

### Erreur : "Cannot connect to server" (Frontend)

1. Vérifier que le Backend tourne : http://localhost:8001/health
2. Vérifier CORS dans `Server/.env` :
   ```env
   CORS_ORIGINS=["http://localhost:5173", "http://localhost:3000"]
   ```

### Erreur : "Module not found" (Backend)

```bash
cd Server
pip install -r requirements.txt
```

### Erreur : "npm ERR!" (Frontend)

```bash
cd uvci-ai-agent/frontend
rm -rf node_modules package-lock.json
npm install
```

### Le modèle IA est lent

C'est normal pour la première requête (chargement du modèle).
Les requêtes suivantes seront plus rapides.

**Alternatives pour accélérer :**
1. Utiliser le `LIGHTWEIGHT_MODEL` dans `.env`
2. Réduire `MAX_NEW_TOKENS` à 256
3. Garder `DEMO_MODE=true` pour tests

---

## 📊 Données et Analytics

### Voir les Statistiques

**API Endpoint :**
http://localhost:8001/api/stats

**Résultat :**
```json
{
  "total_conversations": 25,
  "total_messages": 78,
  "positive_feedback": 15,
  "negative_feedback": 3,
  "satisfaction_rate": 0.83,
  "models_usage": {
    "meta-llama/Llama-3.1-8B-Instruct": 78
  }
}
```

### Données Sauvegardées

Toutes les conversations sont dans :
```
Server/data/interactions/
├── interactions_2024-02-15.jsonl
├── feedback.jsonl
├── training_dataset.jsonl  (feedbacks positifs)
└── stats.json
```

---

## 🚀 Déploiement en Production (Futur)

### Frontend

```bash
cd uvci-ai-agent/frontend
npm run build

# Fichiers dans : frontend/dist/
# Déployer sur : Vercel, Netlify, GitHub Pages
```

### Backend

```bash
cd Server

# Option 1 : Railway
git init && git add . && git commit -m "Deploy"
railway login && railway up

# Option 2 : Render
# Créer service Web sur render.com
# Build command : pip install -r requirements.txt
# Start command : python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

---

## 📝 Checklist Finale

Avant d'utiliser le projet, vérifiez :

- [ ] Script `NETTOYER.ps1` exécuté dans uvci-ai-agent
- [ ] Clé API Hugging Face ajoutée dans `Server/.env` (optionnel)
- [ ] Dépendances Server installées (`pip install -r requirements.txt`)
- [ ] Backend démarre sans erreur (`python run.py`)
- [ ] Frontend démarre sans erreur (`.\start_frontend.ps1`)
- [ ] Interface accessible sur http://localhost:5173
- [ ] Message de test envoyé et réponse reçue

✅ **Si tout est coché** : Votre projet est 100% opérationnel !

---

## 🎯 Résumé des Commandes

```bash
# 1. Nettoyer uvci-ai-agent
cd uvci-ai-agent
.\NETTOYER.ps1

# 2. Démarrer Backend (Terminal 1)
cd Server
python run.py

# 3. Démarrer Frontend (Terminal 2)
cd uvci-ai-agent
.\start_frontend.ps1

# 4. Ouvrir navigateur
http://localhost:5173
```

---

## 📞 Besoin d'Aide ?

1. **Vérifier les logs** dans les terminaux
2. **Consulter la documentation** :
   - `Server/README.md` (Backend)
   - `uvci-ai-agent/README_NOUVEAU.md` (Frontend)
3. **Test Manuel API** : http://localhost:8001/docs

Bon développement ! 🚀
