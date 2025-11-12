import unittest
from analysis import get_series, get_crypto_stats, calculate_moving_average

class TestAnalysis(unittest.TestCase):
    """Tests pour le module d'analyse"""
    
    def test_get_series_bitcoin(self):
        """Vérifie qu'on peut récupérer les données Bitcoin"""
        df = get_series('Bitcoin')
        
        self.assertIsNotNone(df)
        self.assertGreater(len(df), 0)
        self.assertIn('prix_actuel', df.columns)
        self.assertIn('timestamp', df.columns)
    
    def test_get_crypto_stats_bitcoin(self):
        """Vérifie les stats de Bitcoin"""
        stats = get_crypto_stats('Bitcoin')
        
        self.assertIsNotNone(stats)
        self.assertIn('prix_actuel', stats)
        self.assertIn('prix_min', stats)
        self.assertIn('prix_max', stats)
        self.assertGreater(stats['prix_actuel'], 0)
    
    def test_calculate_moving_average(self):
        """Vérifie le calcul de moyenne mobile"""
        df = get_series('Bitcoin')
        df_with_ma = calculate_moving_average(df, window=7)
        
        self.assertIn('ma_7', df_with_ma.columns)
    
    def test_prix_coherents(self):
        """Vérifie que prix_min <= prix_actuel <= prix_max"""
        stats = get_crypto_stats('Bitcoin')
        
        self.assertLessEqual(stats['prix_min'], stats['prix_actuel'])
        self.assertLessEqual(stats['prix_actuel'], stats['prix_max'])
        self.assertLessEqual(stats['prix_min'], stats['prix_max'])


if __name__ == '__main__':
    unittest.main()