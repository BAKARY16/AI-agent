# 🎨 Guide de Personnalisation Avancée

Guide pour **BAKARY SINON** - Comment personnaliser encore plus votre projet

---

## 🔧 Personnalisations Déjà Appliquées

✅ **Nom du développeur** dans le prompt système de l'IA
✅ **Message de bienvenue** personnalisé
✅ **En-tête de l'interface** avec votre nom
✅ **Documentation** mise à jour
✅ **Fichier CREDITS.md** créé

---

## 🎯 Personnalisations Supplémentaires Possibles

### 1. Changer les Couleurs de l'Interface

**Fichier** : `uvci-ai-agent/frontend/tailwind.config.js`

```javascript
module.exports = {
  theme: {
    extend: {
      colors: {
        'uvci-primary': '#1E40AF',      // Bleu principal
        'uvci-secondary': '#10B981',    // Vert
        'uvci-accent': '#F59E0B',       // Orange
      }
    }
  }
}
```

Puis dans `App.tsx`, remplacez les couleurs :
- `bg-gray-900` → `bg-uvci-primary`
- `bg-gray-100` → `bg-uvci-secondary`

### 2. Ajouter Votre Logo Personnel

**Remplacez** : `uvci-ai-agent/frontend/src/logo.png`

Par votre propre logo (format PNG, taille recommandée : 200x60px)

### 3. Personnaliser les Réponses de l'IA

**Fichier** : `Server/app/services/groq_service.py`

Ligne 52-74, vous pouvez ajouter :

```python
content: """Tu es un assistant académique intelligent pour l'UVCI.

Développé par BAKARY SINON, ingénieur passionné d'IA.

PERSONNALITÉ :
- Toujours poli et encourageant
- Utilise des exemples du contexte ivoirien quand c'est possible
- Patient avec les débutants
- Rigoureux dans les explications

SPÉCIALITÉS :
- Programmation (Python, JavaScript, etc.)
- Mathématiques et sciences
- Intelligence artificielle
- [Ajoutez vos domaines d'expertise]

STYLE DE RÉPONSE :
- Commence par une salutation chaleureuse
- Structure les réponses avec des points
- Donne toujours un exemple concret
- Termine par une question ou encouragement
"""
```

### 4. Ajouter des Fonctionnalités Spécifiques UVCI

**Créer** : `Server/app/services/uvci_tools.py`

```python
async def search_uvci_courses():
    """Recherche dans les cours UVCI"""
    # Connectez-vous à la base de données UVCI
    pass

async def get_exam_schedule():
    """Récupère le calendrier des examens"""
    # Intégration avec système UVCI
    pass
```

### 5. Modifier le Titre de la Page

**Fichier** : `uvci-ai-agent/frontend/index.html`

```html
<title>Assistant IA UVCI - par BAKARY SINON</title>
<meta name="description" content="Assistant IA intelligent développé par BAKARY SINON pour l'UVCI">
```

### 6. Ajouter un Footer avec Vos Infos

**Fichier** : `uvci-ai-agent/frontend/src/App.tsx`

Après le conteneur de messages, ajoutez :

```typescript
{/* Footer */}
<footer className="border-t border-gray-200 bg-gray-50 px-6 py-3">
    <div className="max-w-4xl mx-auto flex items-center justify-between">
        <p className="text-xs text-gray-500">
            © 2026 BAKARY SINON - Fablab UVCI
        </p>
        <p className="text-xs text-gray-500">
            Propulsé par Groq AI & Llama-3.1
        </p>
    </div>
</footer>
```

### 7. Personnaliser les Messages d'Erreur

**Fichier** : `uvci-ai-agent/frontend/src/App.tsx`

Ligne 80-85, changez :

```typescript
const errorMsg: Message = {
    id: `error-${Date.now()}`,
    role: 'assistant',
    content: `Désolé, je rencontre un problème technique.

Si le problème persiste, contactez BAKARY SINON au Fablab UVCI.

Erreur : ${error.message}`,
    timestamp: new Date(),
};
```

### 8. Ajouter des Statistiques Utilisateur

**Créer** : `Server/app/api/routes/analytics.py`

```python
@router.get("/api/my-stats")
async def get_user_stats(user_id: str):
    """Statistiques personnalisées par utilisateur"""
    return {
        "questions_posees": 150,
        "sujets_favoris": ["Python", "Maths", "IA"],
        "temps_apprentissage": "25h",
        "progression": "85%"
    }
```

### 9. Ajouter Votre Photo/Avatar

**Créer** : `uvci-ai-agent/frontend/src/avatar.jpg`

Puis dans `App.tsx` :

```typescript
import Avatar from './avatar.jpg';

// Dans le header
<div className="flex items-center gap-2">
    <img src={Avatar} className="w-8 h-8 rounded-full" />
    <span className="text-xs">Développé par BAKARY</span>
</div>
```

### 10. Créer une Page "À Propos"

**Créer** : `uvci-ai-agent/frontend/src/About.tsx`

```typescript
export function About() {
    return (
        <div className="p-8">
            <h1>À Propos</h1>
            <p>Développé par BAKARY SINON</p>
            <p>Ingénieur passionné d'IA</p>
            <p>Fablab UVCI - Côte d'Ivoire</p>

            <h2>Technologies</h2>
            <ul>
                <li>Groq AI - Llama-3.1-8B</li>
                <li>FastAPI + React</li>
                <li>TypeScript + Tailwind CSS</li>
            </ul>
        </div>
    );
}
```

---

## 🚀 Fonctionnalités Futures Suggérées

### Pour étendre encore plus le projet :

1. **Authentification**
   - Connexion étudiants UVCI
   - Profils utilisateurs
   - Historique des conversations

2. **Base de Connaissances**
   - Importer les cours UVCI
   - PDF, documents, vidéos
   - Recherche sémantique

3. **Mode Hors-ligne**
   - Modèle local avec Ollama
   - Réponses sans Internet

4. **Multilingue**
   - Support Anglais
   - Autres langues africaines

5. **Gamification**
   - Points et badges
   - Challenges quotidiens
   - Classement des étudiants

6. **Voice to Text**
   - Poser des questions vocalement
   - Réponses audio

---

## 📞 Support Personnalisation

Si vous voulez ajouter une fonctionnalité spécifique, référez-vous à :

- **Backend** : `Server/app/`
- **Frontend** : `uvci-ai-agent/frontend/src/`
- **IA** : `Server/app/services/groq_service.py`
- **Config** : `Server/.env`

---

**Bon développement BAKARY ! 🚀**

*Ce projet est à 100% le vôtre - continuez à l'améliorer et innover !*
