# 🚀 CryptoTracker

**Système automatisé de suivi et d'analyse de cryptomonnaies en temps réel**

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📋 Table des matières

- [Aperçu](#aperçu)
- [Fonctionnalités](#fonctionnalités)
- [Architecture](#architecture)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Structure du projet](#structure-du-projet)
- [API et Données](#api-et-données)
- [Tests](#tests)
- [Captures d'écran](#captures-décran)
- [Auteur](#auteur)

---

## 🎯 Aperçu

CryptoTracker est une application complète de suivi de cryptomonnaies qui :
- 📊 Collecte automatiquement les prix depuis l'API CoinGecko
- 💾 Stocke l'historique dans SQLite
- 📈 Génère des analyses et graphiques (moyennes mobiles, variations)
- 🔔 Envoie des alertes en cas de variation importante
- 🌐 Propose un dashboard web interactif avec Flask

Développé en **7 jours** comme projet d'apprentissage Python complet.

---

## ✨ Fonctionnalités

### 📊 Collecte de données
- ✅ Récupération automatique via API CoinGecko (gratuit, sans clé)
- ✅ 7 métriques par crypto : prix, market cap, volumes, variations 24h/7j
- ✅ Historisation complète dans SQLite
- ✅ Support de cryptos personnalisées

### 📈 Analyses
- ✅ Moyennes mobiles (configurable : 7, 14, 30 jours)
- ✅ Statistiques (min, max, moyenne, variation totale)
- ✅ Top gainers/losers
- ✅ Export CSV et JSON

### 📉 Visualisations
- ✅ Graphique prix + moyenne mobile
- ✅ Bar chart des variations
- ✅ Heatmap des volumes
- ✅ Génération automatique de PNG

### 🔔 Système d'alertes
- ✅ Alertes console en temps réel
- ✅ Seuils configurables (défaut : ±5%)
- ✅ Support email SMTP (optionnel)

### 🌐 Dashboard Web
- ✅ Interface moderne et responsive
- ✅ Vue d'ensemble du marché
- ✅ Pages détaillées par crypto
- ✅ Ajout de nouvelles cryptos via formulaire

### ⏰ Automatisation
- ✅ Scheduler avec APScheduler
- ✅ Collecte périodique (configurable)
- ✅ Vérification automatique des alertes

### 🧪 Tests
- ✅ Tests unitaires (database, analysis, alerts)
- ✅ Validation de l'intégrité des données
- ✅ 12 tests automatisés

---

## 🏗️ Architecture
```
┌─────────────────┐
│   API CoinGecko │
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌──────────────┐
│ fetch_prices.py │─────▶│ SQLite DB    │
└─────────────────┘      └──────┬───────┘
         │                       │
         ▼                       ▼
┌─────────────────┐      ┌──────────────┐
│   scheduler.py  │      │ analysis.py  │
│  (Automation)   │      │  (Pandas)    │
└─────────────────┘      └──────┬───────┘
         │                       │
         ▼                       ▼
┌─────────────────┐      ┌──────────────┐
│    alerts.py    │      │ plotting.py  │
│   (Alertes)     │      │ (Matplotlib) │
└─────────────────┘      └──────┬───────┘
                                 │
                                 ▼
                         ┌──────────────┐
                         │   app.py     │
                         │   (Flask)    │
                         └──────────────┘
```

---

## 🚀 Installation

### Prérequis
- Python 3.12+
- pip
- Git

### Étapes

1. **Cloner le repository**
```bash
git clone https://github.com/votre-username/CryptoTracker.git
cd CryptoTracker
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Initialiser la base de données**
```bash
python init_db.py
python populate_cryptos.py
```

5. **Première collecte de données**
```bash
python fetch_prices.py
```

---

## 💻 Utilisation

### 🌐 Lancer le dashboard web
```bash
python app.py
```

Puis ouvrir : `http://127.0.0.1:5000`

### 📊 Collecter les prix manuellement
```bash
python fetch_prices.py
```

### 🔔 Vérifier les alertes
```bash
python alerts.py
```

### 📈 Générer les graphiques
```bash
python plotting.py
```

Les images sont sauvegardées dans `static/`

### ⏰ Lancer le système automatisé
```bash
python scheduler.py
```

Collecte automatique toutes les 10 minutes. Arrêt : `CTRL+C`

### 🧪 Lancer les tests
```bash
python -m unittest discover tests
```

### 🎬 Menu interactif (Windows)
```bash
run.bat
```

---

## 📁 Structure du projet
```
CryptoTracker/
│
├── 📄 app.py                    # Application Flask
├── 📄 fetch_prices.py           # Collecte des données API
├── 📄 analysis.py               # Analyses et statistiques
├── 📄 plotting.py               # Génération de graphiques
├── 📄 alerts.py                 # Système d'alertes
├── 📄 scheduler.py              # Automatisation
│
├── 📄 init_db.py                # Initialisation DB
├── 📄 populate_cryptos.py       # Ajout cryptos initiales
├── 📄 schema.sql                # Schéma de la base
│
├── 📂 templates/                # Templates HTML
│   ├── base.html
│   ├── index.html
│   ├── coin_detail.html
│   └── settings.html
│
├── 📂 static/                   # Fichiers statiques
│   ├── bitcoin_trend.png
│   ├── top_gainers.png
│   └── volume_heatmap.png
│
├── 📂 tests/                    # Tests unitaires
│   ├── test_database.py
│   ├── test_analysis.py
│   └── test_alerts.py
│
├── 📄 cryptotracker.db          # Base de données SQLite
├── 📄 requirements.txt          # Dépendances Python
├── 📄 README.md                 # Ce fichier
├── 📄 README_ANALYSIS.md        # Doc module analyse
├── 📄 README_AUTOMATION.md      # Doc automatisation
└── 📄 .gitignore                # Fichiers ignorés
```

---

## 🔌 API et Données

### CoinGecko API

- **Endpoint** : `https://api.coingecko.com/api/v3/coins/{id}`
- **Gratuit** : Pas de clé API requise
- **Limite** : 50 requêtes/minute
- **Documentation** : https://www.coingecko.com/api/documentation

### Base de données

**Table `cryptos`**
- `id` : Identifiant unique
- `nom` : Nom complet (ex: Bitcoin)
- `symbole` : Ticker (ex: BTC)
- `id_coingecko` : ID pour l'API

**Table `historique_prix`**
- `id` : Identifiant unique
- `crypto_id` : Référence vers cryptos
- `timestamp` : Date/heure de collecte
- `prix_actuel` : Prix en USD
- `market_cap` : Capitalisation
- `variation_24h` : Variation 24h (%)
- `variation_7d` : Variation 7j (%)
- `volume_24h` : Volume échangé
- `prix_max_24h` : Plus haut 24h
- `prix_min_24h` : Plus bas 24h

---

## 🧪 Tests

12 tests unitaires couvrant :

- ✅ Structure et intégrité de la DB
- ✅ Présence de données
- ✅ Validité des prix (> 0)
- ✅ Clés étrangères
- ✅ Fonctions d'analyse
- ✅ Cohérence des statistiques
- ✅ Système d'alertes

**Couverture** : ~80% du code critique

---

## 📸 Captures d'écran

### Page d'accueil
![Dashboard](docs/screenshot_home.png)

### Page détails crypto
![Details](docs/screenshot_details.png)

### Graphiques
![Charts](docs/screenshot_charts.png)

---

## 🛠️ Technologies utilisées

- **Backend** : Python 3.12
- **Web Framework** : Flask 3.0
- **Base de données** : SQLite3
- **Analyse de données** : Pandas, NumPy
- **Visualisations** : Matplotlib
- **API** : Requests
- **Automatisation** : APScheduler
- **Tests** : unittest

---

## 📦 Dépendances principales
```
Flask==3.0.0
requests==2.31.0
pandas==2.1.3
matplotlib==3.8.2
numpy==1.26.2
APScheduler==3.10.4
```

---

## 🎓 Apprentissages

Ce projet de 7 jours a permis de pratiquer :

- ✅ Consommation d'API REST
- ✅ Modélisation de base de données
- ✅ Analyse de données avec Pandas
- ✅ Visualisation avec Matplotlib
- ✅ Développement web avec Flask
- ✅ Automatisation de tâches
- ✅ Tests unitaires
- ✅ Git et versioning
- ✅ Documentation technique

---

## 🚧 Améliorations futures

- [ ] Authentification utilisateurs
- [ ] Alertes Telegram/Discord
- [ ] GraphQL API
- [ ] Prédictions ML (LSTM)
- [ ] Mode dark/light
- [ ] Export PDF des rapports
- [ ] Déploiement cloud (Heroku/Railway)
- [ ] CI/CD avec GitHub Actions

---

## 📝 License

MIT License - Voir [LICENSE](LICENSE) pour plus de détails.

---

## 👤 Auteur

**Aka Elogane Chris-Eden**

Projet réalisé dans le cadre d'un apprentissage intensif Python (7 jours).

---

## 🙏 Remerciements

- [CoinGecko](https://www.coingecko.com/) pour l'API gratuite
- [Flask](https://flask.palletsprojects.com/) pour le framework web
- [Matplotlib](https://matplotlib.org/) pour les visualisations

---

**⭐ Si ce projet vous a plu, n'hésitez pas à lui donner une étoile !**