# 🎬 Guide de Démonstration - CryptoTracker

Ce guide vous permet de tester rapidement toutes les fonctionnalités.

---

## 🚀 Démarrage rapide (5 minutes)

### 1️⃣ Installation
```bash
# Cloner le projet
git clone https://github.com/votre-username/CryptoTracker.git
cd CryptoTracker

# Créer l'environnement virtuel
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Installer les dépendances
pip install -r requirements.txt
```

### 2️⃣ Initialisation
```bash
# Créer la base de données
python init_db.py

# Ajouter les cryptos initiales
python populate_cryptos.py

# Première collecte de données
python fetch_prices.py
```

**Résultat attendu :** Message "✅ Collecte terminée !"

---

## 📊 Démonstration des fonctionnalités

### 🌐 Dashboard Web
```bash
python app.py
```

Puis ouvrir : **http://127.0.0.1:5000**

**À tester :**
- ✅ Page d'accueil : Voir les 5-6 cryptos avec prix et variations
- ✅ Cliquer sur "Voir détails" de Bitcoin
- ✅ Observer le graphique et l'historique
- ✅ Aller dans "Paramètres"
- ✅ Ajouter une nouvelle crypto (ex: Polkadot, DOT, polkadot)

---

### 📈 Génération de graphiques
```bash
python plotting.py
```

**Résultat :** 3 fichiers PNG créés dans `static/`
- `bitcoin_trend.png` : Prix + Moyenne Mobile
- `top_gainers.png` : Bar chart des variations
- `volume_heatmap.png` : Heatmap des volumes

**Ouvrir les images pour les visualiser**

---

### 📊 Analyses de données
```bash
python analysis.py
```

**Résultat :** Rapport complet dans la console avec :
- Top movers (variations 24h)
- Statistiques par crypto
- Moyennes mobiles
- Export CSV (`crypto_stats.csv`)

---

### 🔔 Système d'alertes
```bash
python alerts.py
```

**Résultat :**
- Si variation > 5% : Alerte affichée
- Sinon : "✅ Aucune alerte - Tout va bien !"

**Pour tester une alerte :**
Modifier le seuil dans `alerts.py` ligne 35 :
```python
if abs(variation) > 1:  # Au lieu de 5
```

---

### ⏰ Système automatisé
```bash
python scheduler.py
```

**Résultat :**
- Collecte immédiate au démarrage
- Puis toutes les 10 minutes automatiquement
- Alertes vérifiées après chaque collecte

**Arrêt :** `CTRL+C`

**Observation :** Laisser tourner 1-2 minutes pour voir les logs

---

### 🧪 Tests unitaires
```bash
python -m unittest discover tests
```

**Résultat attendu :**
```
...........
----------------------------------------------------------------------
Ran 12 tests in X.XXXs

OK
```

---

## 🎯 Scénario complet (15 minutes)

### Étape 1 : Collecte initiale
```bash
python fetch_prices.py
```

### Étape 2 : Analyser
```bash
python analysis.py
```

### Étape 3 : Visualiser
```bash
python plotting.py
```

### Étape 4 : Dashboard
```bash
python app.py
```
Ouvrir le navigateur et explorer

### Étape 5 : Ajouter une crypto
Dans le dashboard, aller dans "Paramètres" et ajouter :
- Nom : Solana
- Symbole : SOL
- ID CoinGecko : solana

### Étape 6 : Nouvelle collecte
```bash
python fetch_prices.py
```

Maintenant 6 cryptos sont suivies !

### Étape 7 : Automatisation
```bash
python scheduler.py
```

Laisser tourner et observer les logs

---

## 📸 Points d'attention

**✅ À vérifier :**
- Les graphiques s'affichent dans le dashboard
- Les prix sont mis à jour
- Les alertes se déclenchent (si variation > 5%)
- Les tests passent tous

**❌ En cas d'erreur :**
- Vérifier que le venv est activé
- Relancer `pip install -r requirements.txt`
- Vérifier que `cryptotracker.db` existe

---

## 🎬 Vidéo de démonstration

Pour enregistrer une démo vidéo :

1. **Windows** : Utiliser `Xbox Game Bar` (Win + G)
2. **Mac** : QuickTime Player → Nouvel enregistrement d'écran
3. **Toutes plateformes** : OBS Studio (gratuit)

**Durée recommandée :** 2-3 minutes

**Plan suggéré :**
- 0:00-0:30 : Page d'accueil
- 0:30-1:00 : Page détails Bitcoin
- 1:00-1:30 : Graphiques
- 1:30-2:00 : Ajouter une crypto
- 2:00-2:30 : Système automatisé
- 2:30-3:00 : Tests

---

## 🚀 Prêt à démontrer !

Votre projet est maintenant complet et fonctionnel ! 🎉