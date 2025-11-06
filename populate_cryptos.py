import sqlite3

cryptos = [
    ('Bitcoin', 'BTC', 'bitcoin'),
    ('Ethereum', 'ETH', 'ethereum'),
    ('Ripple', 'XRP', 'ripple'),
    ('Cardano', 'ADA', 'cardano'),
    ('Dogecoin', 'DOGE', 'dogecoin')
]

conn = sqlite3.connect('cryptotracker.db')
cur = conn.cursor()

for crypto in cryptos:
    cur.execute('''INSERT INTO cryptos (nom, symbole, id_coingecko) 
                VALUES (?, ?, ?)''', crypto)  # crypto est déjà un tuple !

conn.commit()
conn.close()

print("✅ 5 cryptos ajoutées avec succès !")