### Nom du Projet : **Agent IA UVCI**

---

## 1. Structure du Projet

```
uvci-ai-agent/
│
├── 📄 Documents Principaux
│   ├── INDEX.md                     ← Guide de navigation
│   ├── PRESENTATION.md               ← Vue d'ensemble
│   ├── METHODOLOGIE.md               ← Comment nous avons construit ça
│   ├── VISUAL_GUIDE.md               ← Diagrammes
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
│   │   │   └── __init__.py           ← Initialisation du package
│   │   │   └── evaluate.py           ← Outil pour évaluer les devoirs
│   │   └── __init__.py               ← Initialisation du package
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

---

## 2. Documentation Principale

### 2.1 `INDEX.md`
- Contient un guide complet pour naviguer dans le projet, y compris des liens vers tous les documents importants et des recommandations pour les nouveaux arrivants.

### 2.2 `PRESENTATION.md`
- Vue d'ensemble du projet, des objectifs et des résultats attendus.

### 2.3 `METHODOLOGIE.md`
- Détails sur la méthodologie de développement, y compris les choix technologiques, les bonnes pratiques et les workflows.

### 2.4 `VISUAL_GUIDE.md`
- Diagrammes d'architecture et flux visuels pour aider à comprendre le système.

### 2.5 `ARCHITECTURE.md`
- Détails techniques sur l'architecture du système, y compris les design patterns utilisés.

### 2.6 `README.md`
- Introduction générale au projet, instructions d'installation et d'utilisation.

---

## 3. Code Source

### 3.1 `src/agent/core/agent.py`
- Contient la logique principale de l'agent, y compris la gestion des états et l'orchestration des actions.

### 3.2 `src/api/main.py`
- Point d'entrée pour l'API REST, utilisant FastAPI pour gérer les requêtes.

### 3.3 `src/tools/academic/evaluate.py`
- Outil pour évaluer automatiquement les devoirs, avec une logique d'évaluation intégrée.

### 3.4 `src/memory/memory.py`
- Gestion de la mémoire pour stocker et récupérer des informations pertinentes.

---

## 4. Configuration

### 4.1 `config/settings.py`
- Fichier de configuration centralisé pour gérer les paramètres de l'application.

### 4.2 `.env.example`
- Template pour les variables d'environnement nécessaires à l'application.

### 4.3 `requirements.txt`
- Liste des dépendances Python nécessaires au projet.

### 4.4 `docker-compose.yml`
- Configuration pour exécuter l'application dans des conteneurs Docker.

### 4.5 `Dockerfile`
- Instructions pour construire l'image Docker de l'application.

---

## 5. Tests

### 5.1 `tests/unit/test_agent.py`
- Tests unitaires pour vérifier le bon fonctionnement de l'agent.

### 5.2 `tests/integration/`
- Tests d'intégration pour s'assurer que les différents composants fonctionnent ensemble.

---

## 6. Scripts Utilitaires

### 6.1 `scripts/test_manual.py`
- Script pour exécuter des tests manuels et vérifier le bon fonctionnement de l'application.

---

## 7. Développement et Méthodologie

### 7.1 Méthodologie Agile
- Utilisation d'une approche Agile pour le développement, avec des sprints de deux semaines.

### 7.2 TDD (Test-Driven Development)
- Écriture de tests avant le développement des fonctionnalités pour garantir la qualité du code.

### 7.3 Code Review
- Mise en place d'une checklist de code review pour assurer la qualité du code.

---

## 8. Outils et Ressources

### 8.1 Outils de Développement
- IDE recommandés : VS Code, PyCharm
- Outils de versioning : Git, GitHub
- Outils de test : pytest, pytest-cov

### 8.2 Ressources d'Apprentissage
- Documentation de LangChain, FastAPI, et autres ressources pertinentes.

---

## 9. Conclusion

Ce projet d'agent IA UVCI est conçu pour être un système autonome et évolutif, avec une documentation complète et une méthodologie de développement claire. Les développeurs peuvent commencer à travailler sur le projet en suivant les instructions dans le `INDEX.md` et en utilisant la méthodologie décrite dans le `METHODOLOGIE.md`.

---

## 10. Prochaines Étapes

1. **Configurer l'environnement de développement** en suivant les instructions dans `QUICKSTART.md`.
2. **Commencer le développement** en suivant les recommandations de `METHODOLOGIE.md`.
3. **Contribuer au projet** en ajoutant de nouvelles fonctionnalités ou en améliorant les existantes.

---

Ce plan fournit une base solide pour le développement d'un agent IA autonome, en intégrant les meilleures pratiques et une structure claire pour faciliter la collaboration et l'évolution du projet.