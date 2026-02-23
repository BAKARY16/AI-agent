# 🚀 DÉMARRAGE SIMPLE - UVCI AI Assistant

Guide ultra-simple pour lancer le projet sans erreurs.

## ✅ Prérequis

- Python 3.9+ installé
- Node.js/npm installé
- Deux terminaux ouverts

---

## 📝 ÉTAPE PAR ÉTAPE

### 1️⃣ TERMINAL 1 : Démarrer le Backend

```bash
# Aller dans le dossier Server
cd "c:\Users\USER\Documents\Mes projets\Projet-Fablab\Recherche\Ai-agent\Server"

# Lancer le serveur
python run.py
```

**Vous devriez voir :**
```
==================================================
 Starting UVCI AI Assistant Server...
==================================================

[*] Creating directories...
[+] Directories created!

[*] Server will start on: http://localhost:8001
[*] API docs will be available at: http://localhost:8001/docs

[!] Press Ctrl+C to stop the server

No Hugging Face API key provided. Demo mode enabled.
INFO:     Uvicorn running on http://0.0.0.0:8001
INFO:     Application startup complete.
```

✅ **Si vous voyez ça → Backend OK !**

⚠️ **Si erreur "Port already in use" :**
```bash
# Tuer le processus sur le port 8001
netstat -ano | findstr :8001
taskkill /PID <numero_du_PID> /F
```

---

### 2️⃣ TERMINAL 2 : Démarrer le Frontend

**Ouvrir un NOUVEAU terminal** (laissez le backend tourner)

```bash
# Aller dans le dossier frontend
cd "c:\Users\USER\Documents\Mes projets\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent\frontend"

# Installer les dépendances (première fois seulement)
npm install

# Lancer le frontend
npm run dev
```

**Vous devriez voir :**
```
  VITE v6.0.3  ready in XXX ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help
```

✅ **Si vous voyez ça → Frontend OK !**

---

### 3️⃣ Utiliser l'Application

**Ouvrir votre navigateur :**
```
http://localhost:5173
```

Vous verrez l'interface de chat. **Tapez une question !**

**Exemples :**
- "Expliquez-moi la photosynthèse"
- "Qu'est-ce que Python ?"
- "Comment fonctionne un algorithme de tri ?"

---

## 🐛 Résolution de Problèmes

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

### Le frontend ne se connecte pas au backend

1. Vérifiez que le backend tourne : http://localhost:8001/api/health
2. Rechargez la page du frontend (F5)

### Page blanche

Ouvrez la console du navigateur (F12) et envoyez-moi l'erreur

---

## 📊 Vérifier que Tout Fonctionne

### Test Backend
Ouvrir : http://localhost:8001/docs
✅ Vous devriez voir la documentation Swagger

### Test API Direct
```bash
curl http://localhost:8001/api/health
```

### Test Frontend
Ouvrir : http://localhost:5173
✅ Interface de chat visible

---

## 🔑 Mode Avancé (Optionnel)

Pour utiliser les **vrais modèles IA** au lieu du mode démo :

1. **Créer compte Hugging Face** (gratuit)
   👉 https://huggingface.co/join

2. **Obtenir un token**
   👉 https://huggingface.co/settings/tokens
   - Copier le token (commence par `hf_...`)

3. **Éditer Server/.env**
   ```env
   HUGGINGFACE_API_KEY=hf_VOTRE_TOKEN_ICI
   DEMO_MODE=false
   ```

4. **Redémarrer le backend** (Ctrl+C puis `python run.py`)

---

## 💡 Astuces

- **Backend** tourne sur port **8001**
- **Frontend** tourne sur port **5173**
- **Mode Démo** activé par défaut (pas besoin de clé API)
- **Logs** visibles dans le terminal backend
- **Arrêter** : Ctrl+C dans chaque terminal

---

## 📞 Encore des Problèmes ?

Envoyez-moi :
1. Le message d'erreur complet
2. Quelle étape ne fonctionne pas (Backend ou Frontend)
3. Capture d'écran si possible

---

✅ **Projet prêt à l'emploi !**
