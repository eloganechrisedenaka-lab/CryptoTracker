import sqlite3
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class AlertSystem:
    """Système de gestion des alertes"""
    
    def __init__(self):
        self.db_name = 'cryptotracker.db'
    
    def check_price_alerts(self):
        """Vérifie si des seuils de prix sont franchis"""
        conn = sqlite3.connect(self.db_name)
        cur = conn.cursor()
        
        # Récupère le dernier prix de chaque crypto
        query = """
            SELECT c.nom, h.prix_actuel, h.variation_24h
            FROM historique_prix h
            JOIN cryptos c ON h.cryptos_id = c.id
            WHERE h.timestamp = (
                SELECT MAX(timestamp) 
                FROM historique_prix 
                WHERE cryptos_id = c.id
            )
        """
        
        cur.execute(query)
        results = cur.fetchall()
        conn.close()
        
        alerts = []
        
        for nom, prix, variation in results:
            # Alerte si variation > 5% (à la hausse ou à la baisse)
            if abs(variation) > 5:
                alert_type = "📈 HAUSSE" if variation > 0 else "📉 BAISSE"
                message = f"{alert_type} - {nom}: ${prix:,.2f} ({variation:+.2f}%)"
                alerts.append({
                    'crypto': nom,
                    'prix': prix,
                    'variation': variation,
                    'message': message
                })
        
        return alerts
    
    def log_alert_console(self, alert):
        """Affiche l'alerte dans la console"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f"[{timestamp}] 🔔 ALERTE: {alert['message']}")
    
    def send_email_alert(self, alert, recipient_email, smtp_config=None):
        """
        Envoie une alerte par email (optionnel)
        
        Args:
            alert: Dictionnaire avec les infos de l'alerte
            recipient_email: Email du destinataire
            smtp_config: Configuration SMTP (dict avec server, port, email, password)
        """
        if not smtp_config:
            print("⚠️  Configuration SMTP non fournie, email non envoyé")
            return False
        
        try:
            # Créer le message
            msg = MIMEMultipart()
            msg['From'] = smtp_config['email']
            msg['To'] = recipient_email
            msg['Subject'] = f"🔔 Alerte CryptoTracker - {alert['crypto']}"
            
            body = f"""
            Alerte de prix détectée !
            
            Cryptomonnaie: {alert['crypto']}
            Prix actuel: ${alert['prix']:,.2f}
            Variation 24h: {alert['variation']:+.2f}%
            
            Message: {alert['message']}
            
            ---
            CryptoTracker - Système d'alertes automatique
            """
            
            msg.attach(MIMEText(body, 'plain'))
            
            # Connexion au serveur SMTP
            server = smtplib.SMTP(smtp_config['server'], smtp_config['port'])
            server.starttls()
            server.login(smtp_config['email'], smtp_config['password'])
            
            # Envoi
            server.send_message(msg)
            server.quit()
            
            print(f"✅ Email envoyé à {recipient_email}")
            return True
            
        except Exception as e:
            print(f"❌ Erreur lors de l'envoi de l'email: {e}")
            return False
    
    def process_alerts(self, send_email=False, email_config=None):
        """
        Traite toutes les alertes
        
        Args:
            send_email: Si True, envoie aussi par email
            email_config: Configuration email (dict avec recipient et smtp_config)
        """
        alerts = self.check_price_alerts()
        
        if not alerts:
            print("✅ Aucune alerte - Tout va bien !")
            return []
        
        print(f"\n🔔 {len(alerts)} alerte(s) détectée(s) !\n")
        
        for alert in alerts:
            # Log console (toujours)
            self.log_alert_console(alert)
            
            # Email (optionnel)
            if send_email and email_config:
                self.send_email_alert(
                    alert, 
                    email_config['recipient'],
                    email_config.get('smtp_config')
                )
        
        return alerts


# Fonction standalone pour utilisation facile
def check_alerts():
    """Vérifie les alertes rapidement"""
    alert_system = AlertSystem()
    return alert_system.process_alerts()


if __name__ == "__main__":
    # Test du système d'alertes
    print("🔍 Vérification des alertes...\n")
    check_alerts()