# 🎨 UVCI AI Assistant - Frontend

Interface utilisateur React pour l'assistant académique IA de l'UVCI.

![React](https://img.shields.io/badge/react-18.3.1-61dafb.svg)
![TypeScript](https://img.shields.io/badge/typescript-5.7.2-blue.svg)
![Vite](https://img.shields.io/badge/vite-6.0.3-646cff.svg)
![Tailwind](https://img.shields.io/badge/tailwind-3.4.15-38bdf8.svg)

## 📋 Vue d'Ensemble

Ce dossier contient uniquement la partie **Frontend** (interface utilisateur) du projet.
Le **Backend** (Server avec IA) se trouve dans le dossier `../Server/`

## 🚀 Démarrage Rapide

### 1. Installation des Dépendances

```bash
cd frontend
npm install
```

### 2. Démarrer le Frontend

**Option 1 : Script PowerShell (Recommandé sur Windows)**
```bash
# Depuis uvci-ai-agent/
.\start_frontend.ps1
```

**Option 2 : Commande manuelle**
```bash
cd frontend
npm run dev
```

Le frontend démarre sur **http://localhost:5173**

### ⚠️ IMPORTANT : Le Backend doit être démarré

Le frontend se connecte au backend sur http://localhost:8001

**Pour démarrer le backend :**
```bash
# Dans un autre terminal
cd ../Server
python run.py
```

📘 Voir `../Server/README.md` pour plus de détails sur le backend

## 📁 Structure

```
frontend/
├── src/
│   ├── App.tsx           # Composant principal de chat
│   ├── main.tsx          # Point d'entrée React
│   ├── index.css         # Styles Tailwind
│   └── logo.png          # Logo UVCI
├── package.json          # Dépendances npm
├── vite.config.ts        # Configuration Vite
├── tailwind.config.js    # Configuration Tailwind
└── tsconfig.json         # Configuration TypeScript
```

## 🎨 Stack Technique

| Technologie | Version | Usage |
|-------------|---------|-------|
| **React** | 18.3.1 | Framework UI |
| **TypeScript** | 5.7.2 | Typage statique |
| **Vite** | 6.0.3 | Build tool rapide |
| **Tailwind CSS** | 3.4.15 | Styling utilitaire |
| **Axios** | 1.7.7 | Appels API |
| **Lucide React** | 0.462.0 | Icônes |
| **React Markdown** | 9.0.1 | Rendu markdown |

## 🔗 Connexion au Backend

L'interface se connecte au Server via l'API REST :

```typescript
const API_URL = "http://localhost:8001/api";

// Endpoint principal
POST http://localhost:8001/api/chat
{
  "message": "Votre question",
  "conversation_id": "optional"
}

// Réponse
{
  "response": "Réponse de l'IA",
  "conversation_id": "conv_abc123",
  "model_used": "meta-llama/Llama-3.1-8B-Instruct",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

## 🎯 Fonctionnalités

- ✅ Interface de chat moderne et réactive
- ✅ Affichage des messages utilisateur/assistant
- ✅ Support du markdown dans les réponses
- ✅ Indicateur de chargement animé
- ✅ Gestion d'erreurs avec messages clairs
- ✅ Auto-scroll vers les nouveaux messages
- ✅ Avatars utilisateur/assistant
- ✅ Design responsive (mobile & desktop)

## 🛠️ Développement

### Commandes disponibles

```bash
# Démarrer en mode développement (avec hot-reload)
npm run dev

# Compiler pour production
npm run build

# Prévisualiser la build de production
npm run preview
```

### Structure du code

```typescript
// App.tsx - Composant principal

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
  conversation_id?: string;
  model_used?: string;
}

const [messages, setMessages] = useState<Message[]>([]);
const [input, setInput] = useState('');
const [isLoading, setIsLoading] = useState(false);
```

## 🎨 Personnalisation

### Modifier l'URL de l'API

Éditez `frontend/src/App.tsx` ligne 8 :

```typescript
const API_URL = "http://localhost:8001/api";  // Changez ici
```

### Modifier le port de développement

Éditez `frontend/vite.config.ts` :

```typescript
export default defineConfig({
  server: {
    port: 5173,  // Changez ici
  }
})
```

### Personnaliser les couleurs

Éditez `frontend/tailwind.config.js` :

```javascript
module.exports = {
  theme: {
    extend: {
      colors: {
        'uvci-primary': '#votre-couleur',
      }
    }
  }
}
```

## 🐛 Dépannage

### Erreur : "Cannot connect to server"

1. Vérifiez que le backend est démarré sur http://localhost:8001
2. Testez l'API : http://localhost:8001/health
3. Vérifiez les CORS dans `Server/.env` :
   ```env
   CORS_ORIGINS=["http://localhost:5173", "http://localhost:3000"]
   ```

### Erreur : "Module not found"

```bash
# Réinstaller les dépendances
rm -rf node_modules package-lock.json
npm install
```

### Port 5173 déjà utilisé

```bash
# Windows
netstat -ano | findstr :5173
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5173 | xargs kill -9
```

## 📦 Build pour Production

```bash
# 1. Compiler le frontend
cd frontend
npm run build

# 2. Les fichiers compilés seront dans frontend/dist/

# 3. Déployer frontend/dist/ sur votre serveur web
```

La build optimisée contient :
- Code minifié et compressé
- Assets optimisés
- Tree-shaking appliqué
- Prêt pour CDN

## 🔐 Sécurité

- ✅ Pas de clés API dans le frontend (toutes dans le Server)
- ✅ Validation des entrées côté client
- ✅ CORS configuré sur le backend
- ✅ Pas de stockage de données sensibles en local

## 📚 Ressources

- **React Docs** : https://react.dev
- **Vite Docs** : https://vitejs.dev
- **Tailwind CSS** : https://tailwindcss.com
- **TypeScript** : https://www.typescriptlang.org

## 🤝 Architecture Complète

```
┌───────────────────────────────────┐
│   Frontend (uvci-ai-agent/)       │
│   React + TypeScript + Vite       │
│   Port 5173                       │
└──────────────┬────────────────────┘
               │ HTTP/REST
┌──────────────▼────────────────────┐
│   Backend (Server/)               │
│   FastAPI + Hugging Face          │
│   Port 8001                       │
└──────────────┬────────────────────┘
               │ API
┌──────────────▼────────────────────┐
│   Hugging Face Inference API      │
│   Llama-3.1-8B, Mistral-7B        │
└───────────────────────────────────┘
```

## 📞 Support

Pour questions ou problèmes :

1. Vérifier `../Server/README.md` pour le backend
2. Consulter la doc React/Vite
3. Vérifier les logs console du navigateur (F12)

---

**Partie du projet UVCI AI Assistant** 🎓

**Frontend développé avec ❤️ en React + TypeScript**
