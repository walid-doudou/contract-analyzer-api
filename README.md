# Contract Analyzer 📄

Un SaaS d'analyse de contrats utilisant l'IA pour extraire automatiquement les informations clés des documents légaux.

## 🎯 Objectif

Automatiser l'extraction et l'analyse des informations importantes des contrats (parties, dates, montants, clauses clés, etc.) via une API REST.

## 🏗️ Architecture

Ce projet suit les principes de **Clean Architecture** pour garantir :
- Séparation des responsabilités
- Testabilité
- Indépendance vis-à-vis des frameworks et librairies externes
- Évolutivité

### Structure du projet

```
src/
├── domain/          # Logique métier pure (entities, value objects)
├── application/     # Use cases et logique applicative
├── infrastructure/  # Implémentations concrètes (DB, APIs, etc.)
└── presentation/    # Routes FastAPI et controllers
```

## 🛠️ Stack Technique

- **Framework**: FastAPI
- **Language**: Python 3.11+
- **Dependency Management**: Poetry
- **IA**: OpenAI/Claude API (à définir)
- **Database**: PostgreSQL (à venir)
- **Storage**: AWS S3 (à venir)

## 🚀 Installation

### Prérequis
- Python 3.11+
- Poetry

### Setup

```bash
# Cloner le repo
git clone <your-repo-url>
cd contract-analyzer

# Installer les dépendances
poetry install

# Activer l'environnement virtuel
poetry shell

# Lancer le serveur de développement
uvicorn src.presentation.main:app --reload
```

## 📋 Fonctionnalités (Roadmap)

- [ ] Upload de contrats (PDF, Word)
- [ ] Extraction automatique des informations clés
- [ ] API REST pour interroger les résultats
- [ ] Validation et vérification des données extraites
- [ ] Stockage des contrats et résultats
- [ ] Gestion des utilisateurs et authentification

## 🧪 Tests

```bash
# Lancer les tests
poetry run pytest

# Avec coverage
poetry run pytest --cov=src
```

## 📝 TODO

- [ ] Définir le modèle de domaine (`Contract`)
- [ ] Implémenter le premier use case
- [ ] Setup de l'intégration AI
- [ ] Configuration de la base de données
- [ ] Documentation API (Swagger)

## 🤝 Contribution

Projet personnel en cours de développement.

## 📄 License

MIT

---

**Note**: Ce projet est en phase de développement active. L'architecture et les fonctionnalités évoluent régulièrement.