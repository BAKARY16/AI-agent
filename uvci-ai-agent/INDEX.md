## Projet : Agent IA UVCI

### 1. Structure du Projet

```
uvci-ai-agent/
│
├── 📄 Documents Principaux
│   ├── INDEX.md                    ← Guide de navigation
│   ├── PRESENTATION.md              ← Vue d'ensemble
│   ├── METHODOLOGIE.md              ← Comment nous avons construit ça
│   ├── VISUAL_GUIDE.md              ← Diagrammes
│   ├── ARCHITECTURE.md              ← Architecture détaillée
│   └── README.md                    ← Introduction
│
├── 📁 docs/                         ← Documentation détaillée
│   ├── QUICKSTART.md                ← Démarrage rapide
│   └── DEVELOPMENT_PLAN.md          ← Roadmap 12 semaines
│
├── 📁 src/                          ← Code source
│   ├── agent/core/                  ← Cœur de l'agent
│   │   └── agent.py                 ← Logique principale de l'agent
│   ├── api/                         ← API REST
│   │   └── main.py                  ← Point d'entrée de l'API
│   ├── tools/                       ← Outils de l'agent
│   │   └── academic/                ← Outils académiques
│   │       └── tools.py             ← Outils spécifiques
│   └── memory/                      ← Système de mémoire
│       └── memory.py                ← Gestion de la mémoire
│
├── 📁 config/                       ← Configuration
│   └── settings.py                  ← Paramètres centralisés
│
├── 📁 scripts/                      ← Scripts utilitaires
│   └── test_manual.py               ← Tests interactifs
│
├── 📁 tests/                        ← Tests automatisés
│   ├── unit/                        ← Tests unitaires
│   └── integration/                 ← Tests d'intégration
│
├── 📄 Configuration
│   ├── .env.example                 ← Template configuration
│   ├── requirements.txt             ← Dépendances Python
│   ├── docker-compose.yml           ← Docker Compose
│   └── Dockerfile                   ← Image Docker
│
└── 📁 data/                         ← Données et embeddings
```

### 2. Documents Principaux

- **INDEX.md** : Ce document servira de guide de navigation pour le projet, expliquant les différentes sections et leur contenu.
- **PRESENTATION.md** : Fournira une vue d'ensemble du projet, ce qui a été fait et ce qui est à venir.
- **METHODOLOGIE.md** : Détaillera la méthodologie de développement, les choix technologiques, et les bonnes pratiques à suivre.
- **VISUAL_GUIDE.md** : Inclura des diagrammes et des visualisations pour aider à comprendre l'architecture du système.
- **ARCHITECTURE.md** : Décrira l'architecture détaillée du système, y compris les patterns utilisés.
- **README.md** : Introduction générale au projet, incluant des instructions de base.

### 3. Documentation Détailée

- **docs/QUICKSTART.md** : Un guide pour démarrer rapidement avec le projet, y compris l'installation et les premiers tests.
- **docs/DEVELOPMENT_PLAN.md** : Une roadmap sur 12 semaines, détaillant les tâches et les métriques de succès.

### 4. Code Source

- **src/agent/core/agent.py** : Contiendra la logique principale de l'agent, y compris la gestion des états et des actions.
- **src/api/main.py** : Point d'entrée pour l'API REST, utilisant FastAPI pour gérer les requêtes.
- **src/tools/** : Contiendra les outils spécifiques que l'agent peut utiliser, organisés par catégorie.
- **src/memory/** : Gérer la mémoire de l'agent, permettant de stocker et de récupérer des informations.

### 5. Configuration

- **config/settings.py** : Contiendra les paramètres de configuration centralisés pour l'application.
- **.env.example** : Un exemple de fichier d'environnement pour la configuration des variables sensibles.
- **requirements.txt** : Liste des dépendances Python nécessaires pour le projet.
- **docker-compose.yml** : Configuration pour exécuter le projet dans des conteneurs Docker.
- **Dockerfile** : Instructions pour construire l'image Docker de l'application.

### 6. Tests et Scripts

- **scripts/test_manual.py** : Un script pour exécuter des tests manuels et vérifier le bon fonctionnement de l'agent.
- **tests/** : Contiendra des tests unitaires et d'intégration pour assurer la qualité du code.

### 7. Données

- **data/** : Dossier pour stocker les données et les embeddings nécessaires au fonctionnement de l'agent.

### 8. Bonnes Pratiques

- Suivre les bonnes pratiques de développement, y compris la documentation, les tests, et la gestion des erreurs.
- Utiliser des patterns de conception éprouvés pour assurer la maintenabilité et l'évolutivité du code.

### 9. Outils et Ressources

- Utiliser des outils de développement comme VS Code, Git, pytest, et FastAPI.
- Se référer à des ressources d'apprentissage pour approfondir les connaissances sur les technologies utilisées.

### 10. Conclusion

Ce projet d'agent IA UVCI est conçu pour être un système complet et documenté, permettant aux développeurs de comprendre et de contribuer facilement. En suivant la méthodologie décrite, le projet peut évoluer de manière structurée et efficace.

---

**Prochaines étapes :**
1. Créer les fichiers et dossiers selon la structure ci-dessus.
2. Remplir chaque document avec les informations pertinentes.
3. Commencer le développement de l'agent IA en suivant la méthodologie décrite dans `METHODOLOGIE.md`.