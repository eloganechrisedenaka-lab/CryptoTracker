import unittest
import sqlite3
import os
from datetime import datetime

class TestDatabase(unittest.TestCase):
    """Tests pour la base de données"""
    
    def setUp(self):
        """Préparation avant chaque test"""
        self.db_name = 'cryptotracker.db'
    
    def test_database_exists(self):
        """Vérifie que la DB existe"""
        self.assertTrue(os.path.exists(self.db_name))
    
    def test_cryptos_table_exists(self):
        """Vérifie que la table cryptos existe"""
        conn = sqlite3.connect(self.db_name)
        cur = conn.cursor()
        
        cur.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name='cryptos'
        """)
        
        result = cur.fetchone()
        conn.close()
        
        self.assertIsNotNone(result)
    
    def test_historique_prix_table_exists(self):
        """Vérifie que la table historique_prix existe"""
        conn = sqlite3.connect(self.db_name)
        cur = conn.cursor()
        
        cur.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name='historique_prix'
        """)
        
        result = cur.fetchone()
        conn.close()
        
        self.assertIsNotNone(result)
    
    def test_cryptos_not_empty(self):
        """Vérifie qu'il y a au moins une crypto"""
        conn = sqlite3.connect(self.db_name)
        cur = conn.cursor()
        
        cur.execute("SELECT COUNT(*) FROM cryptos")
        count = cur.fetchone()[0]
        conn.close()
        
        self.assertGreater(count, 0)
    
    def test_historique_not_empty(self):
        """Vérifie qu'il y a des données de prix"""
        conn = sqlite3.connect(self.db_name)
        cur = conn.cursor()
        
        cur.execute("SELECT COUNT(*) FROM historique_prix")
        count = cur.fetchone()[0]
        conn.close()
        
        self.assertGreater(count, 0)
    
    def test_prix_positifs(self):
        """Vérifie que tous les prix sont positifs"""
        conn = sqlite3.connect(self.db_name)
        cur = conn.cursor()
        
        cur.execute("SELECT MIN(prix_actuel) FROM historique_prix")
        min_prix = cur.fetchone()[0]
        conn.close()
        
        self.assertGreater(min_prix, 0)
    
    def test_foreign_key_valid(self):
        """Vérifie que les clés étrangères sont valides"""
        conn = sqlite3.connect(self.db_name)
        cur = conn.cursor()
        
        # Vérifie qu'il n'y a pas de cryptos_id orphelin
        cur.execute("""
            SELECT COUNT(*) 
            FROM historique_prix h
            LEFT JOIN cryptos c ON h.cryptos_id = c.id
            WHERE c.id IS NULL
        """)
        
        orphans = cur.fetchone()[0]
        conn.close()
        
        self.assertEqual(orphans, 0)


if __name__ == '__main__':
    unittest.main()