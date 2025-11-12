from apscheduler.schedulers.blocking import BlockingScheduler
from datetime import datetime
import os
import sys

from fetch_prices import main as fetch_prices
from alerts import check_alerts

def job_collect_prices():
    """Tache : Collecter les prix"""

    print(f"\n{'='*60}")
    print(f"[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}  🔄 Collecte des prix...]")
    print(f"\n{'='*60}")

    try :
        fetch_prices()
        print("✅ Collecte terminée avec succès !\n")
    except Exception as e:
        print(f"❌ Erreur lors de la collecte: {e}\n")

def job_check_alerts():
    """Tâche : Vérifier les alertes"""
    print(f"\n{'='*60}")
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 🔔 Vérification des alertes...")
    print(f"{'='*60}")
    
    try:
        check_alerts()
        print()
    except Exception as e:
        print(f"❌ Erreur lors de la vérification: {e}\n")

def main():
    print("="*60)
    print("🚀 CRYPTOTRACKER - SYSTÈME AUTOMATISÉ")
    print("="*60)
    print(f"Démarrage: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("\n📋 Configuration:")
    print("  - Collecte des prix: toutes les 10 minutes")
    print("  - Vérification alertes: toutes les 10 minutes")
    print("\n⚠️  Appuyez sur CTRL+C pour arrêter\n")
    print("="*60)

    # Créer le scheduler
    scheduler = BlockingScheduler()
    
    # Collecte des prix toutes les 10 minutes
    scheduler.add_job(
        job_collect_prices, 
        'interval', 
        minutes=10,
        id='collect_prices'
    )
    # Vérification des alertes toutes les 10 minutes (1 minute après la collecte)
    scheduler.add_job(
        job_check_alerts, 
        'interval', 
        minutes=10,
        id='check_alerts',
        next_run_time=datetime.now()  # Lance immédiatement au démarrage
    )
    
    # Exécution immédiate au démarrage
    print("🔄 Première collecte au démarrage...\n")
    job_collect_prices()
    
    # Démarrer le scheduler
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        print("\n\n" + "="*60)
        print("🛑 Arrêt du système automatisé")
        print("="*60)
        scheduler.shutdown()

if __name__ == "__main__":
    main()