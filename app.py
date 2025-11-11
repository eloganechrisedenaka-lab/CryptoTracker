from flask import Flask, render_template, redirect, url_for, request
import sqlite3
from analysis import get_series, get_crypto_stats, get_top_movers
from datetime import datetime

app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = 'crypto-tracker-secret-key-2024'

def get_all_cryptos():
    """Récupère toutes les cryptos de la DB"""
    conn = sqlite3.connect('cryptotracker.db')
    cur = conn.cursor()
    cur.execute('SELECT id, nom, symbole FROM cryptos ORDER BY nom')
    cryptos = cur.fetchall()
    conn.close()
    return cryptos


@app.route('/')
def index():
    """Page d'accueil"""
    cryptos = get_all_cryptos()
    movers = get_top_movers()
    
    # Préparer les données pour le template
    crypto_data = []
    for crypto_id, nom, symbole in cryptos:
        stats = get_crypto_stats(nom)
        if stats:
            crypto_data.append({
                'id': crypto_id,
                'nom': nom,
                'symbole': symbole,
                'prix': stats['prix_actuel'],
                'variation': movers[movers['nom'] == nom]['variation_24h'].values[0] if len(movers[movers['nom'] == nom]) > 0 else 0
            })
    
    return render_template('index.html', 
                         cryptos=crypto_data,
                         date=datetime.now().strftime('%Y-%m-%d %H:%M'))


@app.route('/coin/<int:coin_id>')
def coin_detail(coin_id):
    """Page détails d'une crypto"""
    # Récupère les infos de la crypto
    conn = sqlite3.connect('cryptotracker.db')
    cur = conn.cursor()
    cur.execute('SELECT nom, symbole FROM cryptos WHERE id = ?', (coin_id,))
    result = cur.fetchone()
    conn.close()
    
    if not result:
        return "Crypto non trouvée", 404
    
    nom, symbole = result
    
    # Récupère les stats et l'historique
    stats = get_crypto_stats(nom)
    df = get_series(nom)
    
    # Prépare l'historique (derniers 10 enregistrements)
    historique = df.tail(10).to_dict('records')
    
    return render_template('coin_detail.html',
                        nom=nom,
                        symbole=symbole,
                        stats=stats,
                        historique=historique)

@app.route('/settings', methods=['GET', 'POST'])
def settings():
    """Page de paramètres"""
    message = None
    
    if request.method == 'POST':
        # Ajouter une nouvelle crypto
        if 'add_crypto' in request.form:
            nom = request.form.get('nom')
            symbole = request.form.get('symbole')
            id_coingecko = request.form.get('id_coingecko')
            
            if nom and symbole and id_coingecko:
                try:
                    conn = sqlite3.connect('cryptotracker.db')
                    cur = conn.cursor()
                    cur.execute('''INSERT INTO cryptos (nom, symbole, id_coingecko) 
                                VALUES (?, ?, ?)''', (nom, symbole, id_coingecko))
                    conn.commit()
                    conn.close()
                    message = f"✅ {nom} ajouté avec succès !"
                except sqlite3.IntegrityError:
                    message = f"❌ {nom} existe déjà !"
            else:
                message = "❌ Tous les champs sont requis !"
    
    # Récupère toutes les cryptos
    cryptos = get_all_cryptos()
    
    return render_template('settings.html', 
                        cryptos=cryptos,
                        message=message)
if __name__ == '__main__':
    app.run(debug=True)