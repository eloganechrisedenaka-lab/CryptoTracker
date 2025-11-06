import sqlite3

conn = sqlite3.connect('cryptotracker.db')
cur = conn.cursor()

cur.execute('''SELECT cryptos.nom, COUNT(*) as nb_enregistrements FROM historique_prix JOIN cryptos ON historique_prix.cryptos_id = cryptos.id GROUP BY cryptos.nom''')

print("=== Historique par crypto === ")

cur.execute('''
    SELECT cryptos.nom, historique_prix.timestamp, historique_prix.prix_actuel, historique_prix.variation_24h
    FROM historique_prix
    JOIN cryptos ON historique_prix.cryptos_id = cryptos.id
    ORDER BY cryptos.nom, historique_prix.timestamp DESC
''')

crypto_actuel = None
for nom, timestamp, prix, var in cur.fetchall():
    if nom != crypto_actuel:
        print(f"\n{nom}:")
        crypto_actuel = nom
    print(f"  {timestamp} - ${prix:,.2f} ({var:+.2f}%)")

conn.close()