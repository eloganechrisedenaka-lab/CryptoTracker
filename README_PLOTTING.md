# Module de Visualisation CryptoTracker

## Graphiques générés

### 1. `bitcoin_trend.png`
Prix Bitcoin avec moyenne mobile sur 7 périodes.

### 2. `top_gainers.png`
Bar chart des variations 24h de toutes les cryptos.

### 3. `volume_heatmap.png`
Heatmap des volumes d'échange dans le temps.

## Utilisation

Générer tous les graphiques :
```bash
python plotting.py
```

Les images sont sauvegardées dans `static/plots/`.

## Dépendances
- matplotlib
- pandas
- numpy