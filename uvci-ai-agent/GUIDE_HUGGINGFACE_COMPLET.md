# 🎯 Guide Complet : Configuration Hugging Face

## 🚀 Résumé de l'état actuel

✅ **Ce qui fonctionne MAINTENANT:**
- API FastAPI sur http://localhost:8001 (mode démo rapide)
- Interface React/TypeScript sur http://localhost:3001
- Chat fonctionnel avec réponses simulées intelligentes
- Architecture professionnelle complète

⏳ **Prochaine étape : Activer Hugging Face (LLM gratuit et illimité!)**

---

## 📋 Pourquoi Hugging Face ?

| Critère | Hugging Face (GRATUIT) | OpenAI GPT-4 | Anthropic Claude |
|---------|------------------------|---------------|------------------|
| **Coût** | 0€ GRATUIT | ~$0.03/1K tokens | ~$0.015/1K tokens |
| **Limite** | Aucune (avec compte) | Selon paiement | Selon paiement |
| **Modèle** | Mistral-7B, Llama-2 | GPT-4 Turbo | Claude 3 Sonnet |
| **Vitesse** | Rapide avec token | Très rapide | Rapide |
| **Qualité** | ⭐⭐⭐⭐ (excellent) | ⭐⭐⭐⭐⭐ (top) | ⭐⭐⭐⭐⭐ (top) |

**🎯 Conclusion:** Hugging Face est GRATUIT, illimité et largement suffisant pour un agent académique!

---

## 🔧 Configuration en 3 étapes (5 minutes)

### Étape 1 : Créer un compte Hugging Face (GRATUIT)

1. **Aller sur** https://huggingface.co/join
2. **S'inscrire** avec email (ou GitHub/Google)
3. **Confirmer** l'email reçu

✅ **Temps:** 2 minutes

---

### Étape 2 : Générer un token d'API (GRATUIT & ILLIMITÉ)

1. **Se connecter** sur https://huggingface.co
2. **Cliquer** sur votre avatar (en haut à droite)
3. **Aller dans** _Settings_ → _Access Tokens_
4. **Cliquer** sur _New token_
5. **Configuration:**
   - **Name:** `uvci-ai-agent-dev`
   - **Role:** `read` (suffisant pour l'inférence)
   - **Expiration:** `No expiration` (ou 90 jours si vous préférez)
6 **Copier le token** (commence par `hf_...`)

⚠️ **IMPORTANT:** Copiez le token immédiatement, il ne sera plus affiché!

✅ **Temps:** 2 minutes

---

### Étape 3 : Ajouter le token dans votre projet

#### Option A : Fichier `.env` (RECOMMANDÉ)

1. **Créer le fichier `.env`** à la racine du projet:

```bash
cd "c:\Users\USER\Documents\Mes projets\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent"
New-Item -Path ".env" -ItemType File
```

2. **Ajouter votre token** dans `.env`:

```bash
# Configuration Hugging Face (GRATUIT & ILLIMITÉ)
HUGGINGFACE_API_KEY=hf_VOTRE_TOKEN_ICI
# OU (les deux fonctionnent)
HF_TOKEN=hf_VOTRE_TOKEN_ICI

# Modèle à utiliser (optionnel, mistral par défaut)
HUGGINGFACE_MODEL=mistralai/Mistral-7B-Instruct-v0.2
```

3. **Remplacer** `hf_VOTRE_TOKEN_ICI` par votre vrai token

#### Option B : Variable d'environnement PowerShell (TEMPORAIRE)

```powershell
# Pour la session actuelle seulement
$env:HUGGINGFACE_API_KEY = "hf_VOTRE_TOKEN_ICI"
$env:HF_TOKEN = "hf_VOTRE_TOKEN_ICI"
```

⚠️ **Note:** Cette méthode nécessite de redéfinir la variable à chaque nouveau terminal.

✅ **Temps:** 1 minute

---

## 🎯 Activer Hugging Face dans le projet

### Étape 4 : Modifier l'API pour utiliser Hugging Face

Éditez `src/api/main.py` ligne 48:

**AVANT (mode démo):**
```python
agent = create_agent(demo_mode=True, use_huggingface=False)
```

**APRÈS (Hugging Face activé):**
```python
agent = create_agent(demo_mode=False, use_huggingface=True)
```

### Étape 5 : Relancer l'API

```powershell
# Arrêter l'API actuelle (Ctrl+C dans le terminal)
# Puis relancer:
cd "c:\Users\USER\Documents\Mes projets\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent"
venv\Scripts\activate
uvicorn src.api.main:app --host 0.0.0.0 --port 8001
```

### Étape 6 : Vérifier que ça fonctionne

Vous devriez voir dans les logs:

```
🤗 Initialisation avec Hugging Face (GRATUIT!)
🤗 Hugging Face initialisé avec token (modèle: mistralai/Mistral-7B-Instruct-v0.2)
✅ Hugging Face Mistral-7B prêt!
```

---

## 🧪 Tests

### Test 1 : API seule

```powershell
python test_api_quick.py
```

**Résultat attendu:**
```
✅ API répond! Status: 200
💬 Test du chat...
Status: 200
🤖 Réponse de l'agent:
Message: [Réponse générée par Mistral-7B]
Type LLM: huggingface
✅ Chat fonctionne avec Hugging Face!
```

### Test 2 : Interface React

1. **Ouvrir** http://localhost:3001 dans votre navigateur
2. **Taper** "Bonjour, présente-toi"
3. **Vérifier** que l'agent répond avec une vraie réponse IA (pas démo)

---

## 📊 Modèles disponibles (TOUS GRATUITS)

Vous pouvez changer le modèle dans `.env`:

```bash
# Mistral 7B (RECOMMANDÉ - excellent pour le français)
HUGGINGFACE_MODEL=mistralai/Mistral-7B-Instruct-v0.2

# Mixtral 8x7B (Plus puissant, plus lent)
HUGGINGFACE_MODEL=mistralai/Mixtral-8x7B-Instruct-v0.1

# Llama 2 7B Chat
HUGGINGFACE_MODEL=meta-llama/Llama-2-7b-chat-hf

# Zephyr 7B (Bon pour conversations)
HUGGINGFACE_MODEL=HuggingFaceH4/zephyr-7b-beta

# OpenChat 3.5 (Excellent performance/vitesse)
HUGGINGFACE_MODEL=openchat/openchat-3.5-0106
```

---

## ⚡ Performances attendues

### Avec token Hugging Face

- **Temps de réponse:** 2-8 secondes (selon le modèle et la charge)
- **Qualité:** ⭐⭐⭐⭐ (très bon pour usage académique)
- **Coût:** €0 GRATUIT et ILLIMITÉ

### Sans token (mode public)

- **Temps de réponse:** 15-60 secondes (TRÈS lent, non recommandé)
- **Peut timeout** aux heures de pointe
- **Fallback automatique** vers réponses rapides en cas de timeout

---

## 🔧 Dépannage

### Problème 1 : "API timeout"

**Cause:** Mode public sans token, l'API Hugging Face est saturée

**Solution:**
1. Créez un compte et un token (gratuit)
2. Ajoutez le token dans `.env`
3. Relancez l'API

### Problème 2 : "Invalid token"

**Cause:** Token mal copié ou expiré

**Solution:**
1. Vérifiez que le token commence par `hf_`
2. Pas d'espaces avant/après dans `.env`
3. Regénérez un nouveau token si besoin

### Problème 3 : "Model not found"

**Cause:** Nom de modèle incorrect

**Solution:**
Utilisez un des modèles listés ci-dessus, ou vérifiez https://huggingface.co/models

---

## 📚 Prochaines étapes (optionnel)

### Amélioration 1 : Augmenter les performances

Éditez `src/agent/huggingface_llm.py` ligne 22:

```python
temperature: float = 0.5  # Plus bas = plus précis, plus haut = plus créatif
max_tokens: int = 1024    # Réduire pour des réponses plus courtes et rapides
```

### Amélioration 2 : Activer les outils de recherche

L'agent a déjà des outils intégrés:
- `explain_concept`: Expliquer des concepts académiques
- `generate_exercises`: Générer des exercices
- `search_resources`: Rechercher des ressources

Ces outils fonctionnent automatiquement avec Mistral-7B!

### Amélioration 3  : Basculer vers Anthropic ou OpenAI

Si vous avez un budget et voulez une qualité top:

**Pour Anthropic Claude:**
```bash
# Dans .env
ANTHROPIC_API_KEY=votre_clé_anthropic
```

**Pour OpenAI GPT-4:**
```bash
# Dans .env
OPENAI_API_KEY=votre_clé_openai
```

L'agent essaiera automatiquement dans l'ordre: **Hugging Face > Anthropic > OpenAI > Demo**

---

## 🎉 Résumé de ce qui est TERMINÉ

✅ **Backend:**
- API FastAPI avec CORS configuré
- Agent LangGraph avec multi-LLM (Hugging Face, Anthropic, OpenAI)
- Système de fallback intelligent
- Outils académiques intégrés
- Mode démo pour développement rapide

✅ **Frontend:**
- Interface React/TypeScript professionnelle
- Design moderne avec Tailwind CSS
- Chat en temps réel
- Gestion d'erreurs
- Responsive design

✅ **Infrastructure:**
- Structure de projet propre
- Documentation complète
- Scripts PowerShell pour lancer le projet
- Gestion des dépendances (requirements.txt, package.json)

---

## 🚀 Lancement complet du projet

### Méthode 1 : Lancement automatique (RECOMMANDÉ)

```powershell
cd "c:\Users\USER\Documents\Mes projets\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent"
.\start_all.ps1
```

Cela lance:
- API Backend sur http://localhost:8001
- Frontend React sur http://localhost:3001

### Méthode 2 : Lancement manuel

**Terminal 1 - API:**
```powershell
cd "c:\Users\USER\Documents\Mes projets\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent"
venv\Scripts\activate
uvicorn src.api.main:app --host 0.0.0.0 --port 8001
```

**Terminal 2 - Frontend:**
```powershell
cd "c:\Users\USER\Documents\Mes projets\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent\frontend"
npm run dev
```

**Accès:**
- Interface web: http://localhost:3001
- API docs: http://localhost:8001/docs
- API racine: http://localhost:8001

---

## 📞 Support

**En cas de problème:**
1. Vérifiez les logs de l'API (terminal backend)
2. Vérifiez la console du navigateur (F12)
3. Testez avec `python test_api_quick.py`
4. Vérifiez que `.env` contient bien le token

**Configuration actuelle:**
- Mode: DÉMO (rapide pour tester)
- Pour activer Hugging Face: Suivez ce guide!
- Pas de coût, pas de limite!

---

## 🎓 Utilisation académique

L'agent est conçu pour aider les étudiants UVCI:

**Exemples de questions:**
- "Explique-moi ce qu'est un réseau de neurones"
- "Génère 3 exercices Python niveau facile sur les listes"
- "Recherche des cours sur l'apprentissage automatique"
- "Qu'est-ce que la régression linéaire ?"
- "Aide-moi à comprendre les algorithmes de tri"

---

## 🏁 Conclusion

Votre projet est **PRÊT** et **FONCTIONNEL** en mode démo.

**Pour passer en production avec IA réelle:**
1. ✅ Créer compte Hugging Face (2 min - GRATUIT)
2. ✅ Générer token (2 min - GRATUIT)
3. ✅ Ajouter token dans `.env` (1 min)
4. ✅ Modifier `src/api/main.py` ligne 48 (30 sec)
5. ✅ Relancer l'API (30 sec)

**Temps total:** 6 minutes pour un agent IA complet et GRATUIT!

🎉 **Félicitations pour votre agent IA UVCI professionnel!**
