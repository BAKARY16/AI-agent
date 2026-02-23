### Nom du Projet
**Agent IA UVCI**

### Structure du Projet

```
uvci-ai-agent/
│
├── 📄 Documents Principaux
│   ├── INDEX.md                     ← Guide de navigation
│   ├── PRESENTATION.md               ← Vue d'ensemble
│   ├── METHODOLOGIE.md               ← Méthodologie de développement
│   ├── VISUAL_GUIDE.md               ← Diagrammes et visualisations
│   ├── ARCHITECTURE.md               ← Architecture détaillée
│   └── README.md                     ← Introduction
│
├── 📁 docs/                          ← Documentation détaillée
│   ├── QUICKSTART.md                 ← Démarrage rapide
│   └── DEVELOPMENT_PLAN.md           ← Roadmap 12 semaines
│
├── 📁 src/                           ← Code source
│   ├── agent/core/                   ← Cœur de l'agent
│   │   └── agent.py                  ← Logique principale de l'agent
│   ├── api/                          ← API REST
│   │   └── main.py                   ← Point d'entrée de l'API
│   ├── tools/                        ← Outils de l'agent
│   │   ├── academic/                 ← Outils académiques
│   │   │   └── evaluate.py           ← Outil pour évaluer les devoirs
│   │   └── __init__.py               ← Initialisation des outils
│   └── memory/                       ← Système de mémoire
│       └── memory.py                 ← Gestion de la mémoire
│
├── 📁 config/                        ← Configuration
│   └── settings.py                   ← Paramètres centralisés
│
├── 📁 scripts/                       ← Scripts utilitaires
│   └── test_manual.py                ← Tests interactifs
│
├── 📁 tests/                         ← Tests automatisés
│   ├── unit/                         ← Tests unitaires
│   │   └── test_agent.py             ← Tests pour agent.py
│   └── integration/                  ← Tests d'intégration
│
├── 📄 Configuration
│   ├── .env.example                  ← Template de configuration
│   ├── requirements.txt              ← Dépendances Python
│   ├── docker-compose.yml            ← Configuration Docker
│   └── Dockerfile                    ← Image Docker
│
└── 📁 data/                          ← Données et embeddings
```

### Étapes de Développement

1. **Initialisation du Projet**
   - Créer le répertoire principal `uvci-ai-agent`.
   - Créer les sous-répertoires selon la structure ci-dessus.

2. **Création des Documents Principaux**
   - **INDEX.md** : Créer un guide de navigation pour le projet.
   - **PRESENTATION.md** : Rédiger une vue d'ensemble du projet.
   - **METHODOLOGIE.md** : Documenter la méthodologie de développement.
   - **VISUAL_GUIDE.md** : Créer des diagrammes et visualisations.
   - **ARCHITECTURE.md** : Décrire l'architecture détaillée.
   - **README.md** : Fournir une introduction générale au projet.

3. **Développement du Code Source**
   - **agent.py** : Implémenter la logique principale de l'agent IA.
   - **main.py** : Développer l'API REST avec FastAPI.
   - **evaluate.py** : Créer un outil pour évaluer les devoirs des étudiants.
   - **memory.py** : Implémenter la gestion de la mémoire pour l'agent.

4. **Configuration**
   - Créer un fichier `.env.example` pour les variables d'environnement.
   - Rédiger `requirements.txt` pour les dépendances nécessaires.
   - Configurer `docker-compose.yml` et `Dockerfile` pour le déploiement.

5. **Tests**
   - Écrire des tests unitaires dans le répertoire `tests/unit/`.
   - Créer des tests d'intégration dans le répertoire `tests/integration/`.
   - Développer un script de tests interactifs dans `scripts/test_manual.py`.

6. **Documentation**
   - Documenter chaque outil et fonctionnalité dans `docs/QUICKSTART.md` et `docs/DEVELOPMENT_PLAN.md`.
   - Mettre à jour la documentation au fur et à mesure du développement.

7. **Déploiement**
   - Préparer le déploiement avec Docker.
   - Tester le système en staging avant de le mettre en production.

### Outils et Technologies

- **Langages** : Python
- **Frameworks** : FastAPI pour l'API, LangGraph pour l'agent IA
- **Base de Données** : PostgreSQL avec pgvector pour le stockage des embeddings
- **Tests** : pytest pour les tests unitaires et d'intégration
- **Documentation** : MkDocs ou Sphinx pour la documentation

### Conclusion

Ce plan de projet fournit une structure claire et des étapes détaillées pour le développement d'un agent IA autonome. En suivant cette méthodologie, l'équipe pourra travailler de manière organisée et efficace, tout en garantissant la qualité et la maintenabilité du code.