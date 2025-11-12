# CryptoTracker - Automatisation et Alertes

## 🔔 Système d'alertes

### Utilisation

Vérifier les alertes manuellement :
```bash
python alerts.py
```

### Configuration des seuils

Par défaut, une alerte se déclenche si :
- Variation > 5% (hausse ou baisse)

Modifier dans `alerts.py` ligne 35 :
```python
if abs(variation) > 5:  # Changer le seuil ici
```

### Email (optionnel)

Pour activer les alertes email, configurer dans votre code :
```python
email_config = {
    'recipient': 'votre@email.com',
    'smtp_config': {
        'server': 'smtp.gmail.com',
        'port': 587,
        'email': 'votre@email.com',
        'password': 'votre_mot_de_passe'
    }
}
```

---

## ⏰ Automatisation

### Lancer le système automatisé
```bash
python scheduler.py
```

Le système va :
- Collecter les prix toutes les 10 minutes
- Vérifier les alertes automatiquement
- Logger toutes les actions

**Arrêt :** CTRL+C

### Modifier la fréquence

Dans `scheduler.py`, ligne 50-51 :
```python
scheduler.add_job(job_collect_prices, 'interval', minutes=10)  # Changer ici
```

---

## 🧪 Tests

Lancer tous les tests :
```bash
python -m unittest discover tests
```

Lancer un test spécifique :
```bash
python -m unittest tests.test_database
python -m unittest tests.test_analysis
python -m unittest tests.test_alerts
```

### Tests disponibles

**test_database.py**
- Vérification structure DB
- Validation des données
- Intégrité référentielle

**test_analysis.py**
- Fonctions d'analyse
- Cohérence des statistiques
- Moyennes mobiles

**test_alerts.py**
- Système d'alertes
- Structure des messages

---

## 🚀 Déploiement production

### Avec cron (Linux/Mac)
```bash
crontab -e
```

Ajouter :
```
*/10 * * * * cd /chemin/vers/CryptoTracker && python fetch_prices.py
*/10 * * * * cd /chemin/vers/CryptoTracker && python alerts.py
```

### Avec Task Scheduler (Windows)

1. Ouvrir "Planificateur de tâches"
2. Créer une tâche de base
3. Déclencher : Répéter toutes les 10 minutes
4. Action : Démarrer `python.exe fetch_prices.py`

---

## 📊 Logs

Les logs s'affichent dans la console.

Pour sauvegarder dans un fichier :
```bash
python scheduler.py >> logs.txt 2>&1
```