# 🏥 Santé 5G — Plateforme d'Analyse de l'Impact 5G sur la Santé

## 📋 Description

Plateforme de recherche permettant de collecter, analyser et visualiser l'impact potentiel de l'exposition aux ondes 5G sur la santé de la population marocaine. Ce projet est développé dans le cadre d'un Projet de Fin d'Études (PFE).

### Fonctionnalités principales

- **Collecte sécurisée** de données de santé et d'exposition via API REST
- **Anonymisation** automatique des données personnelles (RGPD-compatible)
- **Pipeline ML** pour détecter des corrélations entre exposition 5G et symptômes
- **Dashboard interactif** pour le suivi individuel et les analyses agrégées
- **API de prédiction** avec explicabilité des modèles (SHAP)

## 🏗️ Architecture

```
sante_5g/
├── app/                    # Backend Flask
│   ├── __init__.py         # App factory
│   ├── models.py           # Modèles SQLAlchemy
│   ├── schemas.py          # Schémas Marshmallow
│   ├── utils.py            # Utilitaires (JWT, crypto)
│   ├── api/                # Endpoints REST
│   │   ├── auth.py         # Authentification
│   │   ├── health.py       # Rapports de santé
│   │   ├── exposure.py     # Données d'exposition
│   │   └── predict.py      # Prédictions ML
│   ├── services/           # Logique métier
│   │   ├── anonymization.py
│   │   └── data_pipeline.py
│   └── ml/                 # Modèles ML
├── frontend/               # Dashboard (HTML/CSS/JS)
├── migrations/             # Migrations Alembic
├── tests/                  # Tests pytest
├── docs/                   # Documentation
├── config.py               # Configuration Flask
├── run.py                  # Point d'entrée
└── requirements.txt        # Dépendances Python
```

## 🚀 Installation

### Prérequis
- Python 3.10+
- pip

### Étapes

```bash
# 1. Cloner le dépôt
git clone <url-du-repo>
cd sante_5g

# 2. Créer l'environnement virtuel
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # Linux/Mac

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Configurer l'environnement
copy .env.example .env     # Puis modifier les valeurs

# 5. Initialiser la base de données
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# 6. Lancer le serveur
python run.py
```

Le serveur sera accessible à `http://localhost:5000`.

## 🧪 Tests

```bash
python -m pytest tests/ -v
```

## 📝 Licence

Projet académique — PFE 2025/2026
