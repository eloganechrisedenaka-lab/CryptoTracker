# CryptoTracker

## Description
CryptoTracker est une application qui collecte automatiquement les prix de 5 cryptomonnaies, les stocke dans une base de données SQLite, calcule des analyses (moyennes mobiles, variations %), et envoie des alertes quand certains seuils sont atteints.

## Cryptomonnaies suivies
- Bitcoin (BTC)
- Ethereum (ETH)
- Cardano (ADA)
- Dogecoin (DOGE)
- Ripple (XRP)

## Données collectées
- Prix actuel (USD)
- Market cap
- Variation % 24h
- Variation % 7j
- Volume 24h
- Prix max 24h
- Prix min 24h

## Installation

### 1. Cloner le projet
[On verra ça après avec Git]

### 2. Créer l'environnement virtuel
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Initialiser la base de données
```bash
python init_db.py
```

## Technologies utilisées
- Python 3.12.10
- Flask
- SQLite3
- Requests (API CoinGecko)
- Pandas (analyses)
- Matplotlib (visualisations)
- APScheluder (automatisation)
## Auteur
Aka Elogane Chris-Eden
