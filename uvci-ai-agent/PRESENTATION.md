## Projet : Agent IA UVCI

### 1. Structure du Projet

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
│   │   └── academic/                 ← Outils académiques
│   │       └── tools.py              ← Outils spécifiques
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

### 2. Documents Principaux

- **INDEX.md** : Ce document servira de guide de navigation pour le projet, fournissant des liens vers les autres documents et une vue d'ensemble du projet.
  
- **PRESENTATION.md** : Une vue d'ensemble du projet, expliquant les objectifs et les résultats attendus.

- **METHODOLOGIE.md** : Détails sur la méthodologie de développement, y compris les choix technologiques, l'architecture, et les bonnes pratiques.

- **VISUAL_GUIDE.md** : Diagrammes et visualisations pour aider à comprendre l'architecture et le flux de travail.

- **ARCHITECTURE.md** : Détails sur l'architecture du système, y compris les patterns utilisés et les décisions prises.

- **README.md** : Introduction générale au projet, y compris des instructions d'installation et d'utilisation.

### 3. Documentation Complète

#### 3.1 Guides Conceptuels

- **PRESENTATION.md** : Vue d'ensemble du projet.
- **METHODOLOGIE.md** : Comment le projet a été construit.
- **VISUAL_GUIDE.md** : Diagrammes et visualisations.
- **ARCHITECTURE.md** : Architecture détaillée du système.

#### 3.2 Guides Pratiques

- **docs/QUICKSTART.md** : Démarrage rapide pour installer et tester le projet.
- **docs/DEVELOPMENT_PLAN.md** : Plan de développement sur 12 semaines.

### 4. Code Source

#### 4.1 Fichiers et Dossiers

- **src/agent/core/agent.py** : Cœur de l'agent, contenant la logique principale.
- **src/api/main.py** : Point d'entrée de l'API REST, utilisant FastAPI.
- **src/tools/academic/tools.py** : Outils académiques pour l'agent.
- **src/memory/memory.py** : Gestion de la mémoire pour l'agent.

### 5. Configuration

- **.env.example** : Template pour la configuration des variables d'environnement.
- **requirements.txt** : Liste des dépendances Python nécessaires au projet.
- **docker-compose.yml** : Configuration pour exécuter le projet dans un conteneur Docker.
- **Dockerfile** : Instructions pour créer l'image Docker du projet.

### 6. Tests et Scripts

- **scripts/test_manual.py** : Script pour exécuter des tests manuels.
- **tests/unit/** : Dossier pour les tests unitaires.
- **tests/integration/** : Dossier pour les tests d'intégration.

### 7. Données

- **data/** : Dossier pour stocker les données et les embeddings nécessaires au fonctionnement de l'agent.

### 8. Outils et Ressources

#### 8.1 Outils de Développement

- **IDE** : Utiliser VS Code ou PyCharm pour le développement.
- **Versioning** : Utiliser Git pour le contrôle de version.
- **Testing** : Utiliser pytest pour les tests unitaires et d'intégration.
- **Linting & Formatting** : Utiliser black et flake8 pour le formatage et le linting du code.

#### 8.2 Ressources d'Apprentissage

- **LangChain Docs** : Documentation officielle de LangChain.
- **FastAPI Guide** : Documentation officielle de FastAPI.
- **Prompt Engineering** : Ressources sur l'ingénierie des prompts.

### 9. Métriques de Succès

- **Métriques Techniques** : Temps de développement, couverture de tests, bugs en production.
- **Métriques Qualité** : Complexité cyclomatique, duplication de code, documentation à jour.
- **Métriques Business** : Satisfaction utilisateur, temps de réponse, taux d'adoption.

### 10. Conclusion

Ce projet d'agent IA UVCI est conçu pour être un système complet et documenté, avec une méthodologie claire et des outils pour réussir. Les étapes suivantes consistent à remplir chaque document, à développer le code source, et à suivre la méthodologie décrite pour garantir un développement efficace et de qualité.

---

**Prochaine étape : Commencer par le document [PRESENTATION.md](PRESENTATION.md) pour avoir une vue d'ensemble du projet.**