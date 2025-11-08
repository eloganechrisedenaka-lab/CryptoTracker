import sqlite3
import pandas as pd
from datetime import datetime, timedelta

def get_series(coin_name, days=None):
    """
    Récupère l'historique d'une crypto
    
    Args:
        coin_name: Nom de la crypto (ex: 'Bitcoin')
        days: Nombre de jours à récupérer (None = tout)
    
    Returns:
        DataFrame pandas avec les données
    """
    conn = sqlite3.connect('cryptotracker.db')
    
    # Une seule requête SQL qui fait tout
    # h.= depuis la table `historique_prix` (alias `h`)
    # On sélectionne : date, prix, variations, volume, market cap

    query = """
        SELECT 
            h.timestamp,
            h.prix_actuel,
            h.variation_24h,
            h.variation_7d,
            h.volume_24h,
            h.market_cap
        FROM historique_prix h
        JOIN cryptos c ON h.cryptos_id = c.id
        WHERE c.nom = ?
        ORDER BY h.timestamp ASC
    """
    # ou h.*
    
    # Pandas charge directement le résultat en DataFrame
    df = pd.read_sql_query(query, conn, params=(coin_name,))
    conn.close()
    
    # Convertir timestamp en datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    return df

def calculate_moving_average(df, window=7):
    """
    Calcule la moyenne mobile
    
    Args:
        df: DataFrame avec les données
        window: Nombre de jours pour la moyenne (défaut: 7)
    
    Returns:
        DataFrame avec colonne 'ma_7' ajoutée
    """
    # moyenne mobile
    df['ma_7'] = df['prix_actuel'].rolling(window=window).mean()
    return df

def get_top_movers():
    """
    Trouve les cryptos qui ont le plus bougé (gainers et losers)
    
    Returns:
        DataFrame avec les variations par crypto
    """

    conn = sqlite3.connect('cryptotracker.db')

    #Récupère la dernière variation de chaque crypto

    query = """
        SELECT
            c.nom,
            c.symbole,
            h.prix_actuel,
            h.variation_24h,
            h.variation_7d,
            h.timestamp
        FROM historique_prix h
        JOIN cryptos c ON h.cryptos_id = c.id
        WHERE h.timestamp = (
            SELECT MAX(timestamp)
            FROM historique_prix
            WHERE cryptos_id = c.id
        )
        ORDER BY h.variation_24h DESC

"""
    df = pd.read_sql_query(query, conn)
    conn.close

    return df

def get_crypto_stats(coin_name) :
    """
    Calcule les statistiques d'une crypto
    
    Args:
        coin_name: Nom de la crypto
    
    Returns:
        Dictionnaire avec les stats
    """

    df = get_series(coin_name)
    
    if len(df) == 0:
        return None
    stats = {
        'nom': coin_name, 
        'nb_enregistrer': len(df),
        'prix_actuel': df['prix_actuel'].iloc[-1],
        'prix_min' : df['prix_actuel'].min(),
        'prix_max' : df['prix_actuel'].max(),
        'prix_moyen' : df['prix_actuel'].mean(),
        'variation_totale_%' : ((df['prix_actuel'].iloc[-1]-df['prix_actuel'].iloc[0]) / df ['prix_actuel'].iloc[0] * 100),
        'timestamp_debut' : df ['timestamp'].iloc[0],
        'timestamp_fin' : df ['timestamp'].iloc[-1]




    }
    return stats

def export_stats_to_csv():
    """Exporte les stats de toutes les cryptos en CSV"""
    cryptos = ['Bitcoin', 'Ethereum', 'Ripple', 'Cardano', 'Dogecoin']

    stats_list = []
    for coin in cryptos :
        stats = get_crypto_stats(coin)
        if stats :
            stats_list.append(stats)

    df = pd.DataFrame(stats_list)
    df.to_csv('cryptos_stats.csv', index=False)
    print("✅ Fichier crypto_stats.csv créé !")
    return df

def export_series_to_json(coin_name):
    """Exporte l'historique d'une crypto en JSON"""

    df = get_series(coin_name)

    #convertis en dico puis json

    df.to_json(f'{coin_name.lower()}_history.json', orient='records', date_format='iso')
    print(f"✅ Fichier {coin_name.lower()}_history.json créé !")

def main():
    """Menu principal d'analyse"""
    print("=" * 50)
    print("    CRYPTOTRACKER - ANALYSE DE DONNÉES")
    print("=" * 50)
    
    # 1. Top Movers
    print("\n📊 TOP MOVERS (24h)")
    print("-" * 50)
    movers = get_top_movers()
    print(movers[['nom', 'symbole', 'variation_24h']].to_string(index=False))
    
    # 2. Stats de toutes les cryptos
    print("\n📈 STATISTIQUES PAR CRYPTO")
    print("-" * 50)
    cryptos = ['Bitcoin', 'Ethereum', 'Ripple', 'Cardano', 'Dogecoin']
    
    for coin in cryptos:
        stats = get_crypto_stats(coin)
        print(f"\n{coin} ({stats['nb_enregistrer']} enregistrements):")
        print(f"  Prix actuel: ${stats['prix_actuel']:,.2f}")
        print(f"  Min/Max: ${stats['prix_min']:,.2f} / ${stats['prix_max']:,.2f}")
        print(f"  Variation totale: {stats['variation_totale_%']:+.2f}%")
    
    # 3. Moyenne mobile Bitcoin
    print("\n📉 MOYENNE MOBILE BITCOIN (7 périodes)")
    print("-" * 50)
    df_btc = get_series('Bitcoin')
    df_btc = calculate_moving_average(df_btc, window=7)
    print(df_btc[['timestamp', 'prix_actuel', 'ma_7']].tail(5).to_string(index=False))
    
    # 4. Export
    print("\n💾 EXPORT DES DONNÉES")
    print("-" * 50)
    export_stats_to_csv()
    
    print("\n✅ Analyse terminée !")


if __name__ == "__main__":
    main()