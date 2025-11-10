import matplotlib.pyplot as plt
import pandas as pd
from analysis import get_series, calculate_moving_average, get_top_movers
import os

#configuration matplotlib

plt.style.use('seaborn-v0_8-darkgrid') #stytle moderne
plt.rcParams['figure.figsize'] = (12,6) #taille par défaut

#Dossier de sortie

OUTPUT_DIR = 'static/pltos'

#Créer le dossier s'il n'existe pas

os.makedirs(OUTPUT_DIR, exist_ok=True)

def plot_price_history(coin_name='Bitcoin'):
    """
    Graphique simple du prix dans le temps
    
    Args:
        coin_name: Nom de la crypto
    """

    df = get_series(coin_name)

    plt.figure()
    plt.plot(df['timestamp'], df['prix_actuel'], marker='o', linewidth=2)
    plt.title(f'{coin_name} - Évolution du prix')
    plt.xlabel('Date')
    plt.ylabel('Prix (USD)')
    plt.xticks(rotation=45)
    plt.tight_layout()

    #sauvegarde

    filename =f'{OUTPUT_DIR}/{coin_name.lower()}_simple.png'
    plt.savefig(filename, dpi=150)
    plt.close()

    print(f"✅ Graphique sauvegardé : {filename}")

def plot_bitcoin_trend():
    """
    Graphique Bitcoin : Prix + Moyenne Mobile 7 jours
    """
    # Récupère les données
    df = get_series('Bitcoin')
    df = calculate_moving_average(df, window=7)
    
    # Crée le graphique
    plt.figure(figsize=(14, 7))
    
    # Ligne du prix actuel
    plt.plot(df['timestamp'], df['prix_actuel'], 
            label='Prix actuel', 
            color='#2E86DE', 
            linewidth=2.5, 
            marker='o', 
            markersize=5)
    
    # Ligne de la moyenne mobile
    plt.plot(df['timestamp'], df['ma_7'], 
            label='Moyenne Mobile 7 périodes', 
            color='#EE5A6F', 
            linewidth=2.5, 
            linestyle='--')
def plot_top_gainers():
    """
    Graphique des Top Gainers/Losers (variations 24h)
    """
    # Récupère les données
    df = get_top_movers()
    
    # Prépare les données
    cryptos = df['nom']
    variations = df['variation_24h']
    
    # Couleurs : vert si positif, rouge si négatif
    colors = ['#10AC84' if v > 0 else '#EE5A6F' for v in variations]
    
    # Crée le graphique
    plt.figure(figsize=(12, 7))
    bars = plt.barh(cryptos, variations, color=colors, edgecolor='black', linewidth=1.2)
    
    # Ajoute les valeurs sur les barres
    for i, (bar, val) in enumerate(zip(bars, variations)):
        plt.text(val + 0.1 if val > 0 else val - 0.1, 
                i, 
                f'{val:+.2f}%', 
                va='center', 
                ha='left' if val > 0 else 'right',
                fontsize=11,
                fontweight='bold')
    
    # Mise en forme
    plt.title('Top Movers - Variation 24h', fontsize=16, fontweight='bold')
    plt.xlabel('Variation (%)', fontsize=12)
    plt.ylabel('Cryptomonnaie', fontsize=12)
    plt.axvline(x=0, color='black', linewidth=0.8, linestyle='-')
    plt.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    
    # Sauvegarde
    filename = f'{OUTPUT_DIR}/top_gainers.png'
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"✅ Graphique sauvegardé : {filename}")
    
    # Mise en forme
    plt.title('Bitcoin - Prix vs Moyenne Mobile', fontsize=16, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Prix (USD)', fontsize=12)
    plt.legend(loc='best', fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Sauvegarde
    filename = f'{OUTPUT_DIR}/bitcoin_trend.png'
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"✅ Graphique sauvegardé : {filename}")
def plot_volume_heatmap():
    """
    Heatmap des volumes d'échange par crypto
    """
    import numpy as np
    
    # Récupère les volumes de chaque crypto
    cryptos = ['Bitcoin', 'Ethereum', 'Ripple', 'Cardano', 'Dogecoin']
    data = []
    
    for coin in cryptos:
        df = get_series(coin)
        volumes = df['volume_24h'].values
        data.append(volumes)
    
    # Convertir en array numpy et normaliser pour la visualisation
    data_array = np.array(data)
    
    # Créer la heatmap
    plt.figure(figsize=(14, 8))
    
    im = plt.imshow(data_array, cmap='YlOrRd', aspect='auto')
    
    # Axes
    plt.yticks(range(len(cryptos)), cryptos, fontsize=12)
    plt.xticks(range(len(data[0])), 
               [f'T{i+1}' for i in range(len(data[0]))], 
               fontsize=10)
    
    # Colorbar
    cbar = plt.colorbar(im)
    cbar.set_label('Volume 24h (USD)', fontsize=12)
    
    # Ajouter les valeurs dans les cellules
    for i in range(len(cryptos)):
        for j in range(len(data[i])):
            text = plt.text(j, i, f'{data[i][j]/1e9:.1f}B',
                        ha="center", va="center", 
                        color="black", fontsize=9, fontweight='bold')
    
    # Mise en forme
    plt.title('Heatmap des Volumes d\'Échange (24h)', fontsize=16, fontweight='bold')
    plt.xlabel('Période', fontsize=12)
    plt.ylabel('Cryptomonnaie', fontsize=12)
    plt.tight_layout()
    
    # Sauvegarde
    filename = f'{OUTPUT_DIR}/volume_heatmap.png'
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"✅ Graphique sauvegardé : {filename}")
if __name__ =="__main__" :
    print("🎨 Génération des graphiques...\n")
    
    plot_bitcoin_trend()
    plot_top_gainers()
    plot_volume_heatmap()
    
    print("\n✅ Tous les graphiques générés !")