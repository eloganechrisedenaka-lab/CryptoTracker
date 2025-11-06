import sqlite3
import requests
from datetime import datetime

def fetch_crypto_data(id_coingecko):
    """Récupère les données d'une crypto depuis CoinGecko"""

    url=f"https://api.coingecko.com/api/v3/coins/{id_coingecko}"
    reponse = requests.get(url)
    data = reponse.json()

    return data['market_data']


def insert_price_data(cur,cryptos_id, market_data):
    """Insère les données de prix dans la base"""
    prix_actuel = market_data['current_price']['usd']
    market_cap = market_data['market_cap']['usd']
    var_24 = market_data['price_change_percentage_24h']
    var_7d = market_data['price_change_percentage_7d']
    vol_24 = market_data['total_volume']['usd']
    prix_max_24 = market_data['high_24h']['usd']
    prix_min_24 = market_data['low_24h']['usd']
    horodotage = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cur.execute('''INSERT INTO historique_prix(cryptos_id,timestamp,prix_actuel,market_cap,variation_24h,variation_7d,volume_24h,prix_max_24h, prix_min_24h ) VALUES (?,?,?,?,?,?,?,?,?)''',(cryptos_id,horodotage,prix_actuel,market_cap,var_24,var_7d,vol_24, prix_max_24, prix_min_24) )

    pass

def main():
    
    conn = sqlite3.connect('cryptotracker.db')
    cur = conn.cursor()

    #récupère toutes les cryptos de la db 

    cur.execute('SELECT id, id_coingecko FROM cryptos')
    cryptos = cur.fetchall()

    #Pour chaque crypto

    for crypto_id , id_coingecko in cryptos :
        print(f"Récupération de {id_coingecko}...")
        try:
            market_data = fetch_crypto_data(id_coingecko)  # ✅ Stocke le résultat
            insert_price_data(cur, crypto_id, market_data)  # ✅ Maintenant ça existe !


            print(f"  ✅ {id_coingecko} collecté")
        except Exception as e:
            print(f"  ❌ Erreur pour {id_coingecko}: {e}")
            continue # Continue avec la crypto suivante
    conn.commit()
    conn.close()

if __name__ == "__main__":
    main()

    