import unittest
from alerts import AlertSystem

class TestAlerts(unittest.TestCase):
    """Tests pour le système d'alertes"""
    
    def setUp(self):
        """Préparation"""
        self.alert_system = AlertSystem()
    
    def test_check_price_alerts(self):
        """Vérifie que la vérification d'alertes fonctionne"""
        alerts = self.alert_system.check_price_alerts()
        
        self.assertIsInstance(alerts, list)
    
    def test_alert_structure(self):
        """Vérifie la structure d'une alerte"""
        alerts = self.alert_system.check_price_alerts()
        
        if len(alerts) > 0:
            alert = alerts[0]
            self.assertIn('crypto', alert)
            self.assertIn('prix', alert)
            self.assertIn('variation', alert)
            self.assertIn('message', alert)


if __name__ == '__main__':
    unittest.main()