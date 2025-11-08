# Module d'Analyse CryptoTracker

## Fonctions disponibles

### `get_series(coin_name, days=None)`
Récupère l'historique d'une crypto.

**Exemple :**
```python
df = get_series('Bitcoin')
```

### `calculate_moving_average(df, window=7)`
Calcule la moyenne mobile.

### `get_top_movers()`
Trouve les cryptos qui ont le plus varié sur 24h.

### `get_crypto_stats(coin_name)`
Calcule les statistiques d'une crypto.

### `export_stats_to_csv()`
Exporte toutes les stats en CSV.

### `export_series_to_json(coin_name)`
Exporte l'historique en JSON.

## Utilisation

Lancer l'analyse complète :
```bash
python analysis.py
```

## Fichiers générés

- `crypto_stats.csv` : Statistiques de toutes les cryptos
- `bitcoin_history.json` : Historique détaillé