# 🚀 DÉMARRAGE IMMÉDIAT - 3 étapes

## ⚡ Démarrer le Système (2 minutes)

### 1️⃣ Terminal 1 : API Backend

```powershell
cd c:\Users\USER\Documents\"Mes projets"\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent
.\venv\Scripts\activate
python -m uvicorn src.api.main:app --reload --port 8001
```

**Attendez** : `✅ Agent initialisé avec Hugging Face`

---

### 2️⃣ Terminal 2 : Frontend React

```powershell
cd c:\Users\USER\Documents\"Mes projets"\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent\frontend
npm run dev
```

**Attendez** : `Local: http://localhost:3001/`

---

### 3️⃣ Ouvrez votre navigateur

```
👉 http://localhost:3001
```

**C'est Prêt ! 🎉**

---

## 💬 Testez Immédiatement

Posez ces questions dans le chat :

```
1. "Qu'est-ce qu'un réseau de neurones ?"
2. "Explique la régression linéaire"
3. "Génère 3 exercices Python niveau facile"
4. "Comment fonctionne le machine learning ?"
```

**N'oubliez pas** : Cliquez sur 👍 ou 👎 après chaque réponse !

---

## 📊 Voir les Statistiques

```powershell
curl http://localhost:8001/api/stats
```

ou visitez : http://localhost:8001/docs

---

## 🎯 Objectif à Court Terme

1. **Utilisez l'agent** - Posez 20-30 questions
2. **Donnez du feedback** - Minimum 10 👍
3. **Fine-tuning** - Lancez `python scripts/train_model.py --base-data --user-data`

---

## 📚 Aide Complète

- [PROJET_COMPLET.md](PROJET_COMPLET.md) - Récapitulatif complet
- [GUIDE_APPRENTISSAGE.md](GUIDE_APPRENTISSAGE.md) - Guide d'apprentissage
- [README.md](README.md) - Documentation principale

---

## 🆘 Problème ?

**L'API ne démarre pas ?**
```powershell
netstat -ano | findstr :8001
taskkill /PID <PID> /F
# Relancez l'API
```

**Le frontend ne se lance pas ?**
```powershell
cd frontend
npm install
npm run dev
```

**Token invalide ?**
```
Vérifiez .env :
HUGGINGFACE_API_KEY=hf_VOTRE_TOKEN_ICI
```

---

**Bon développement ! 🚀**
