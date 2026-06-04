import sys
import os
import unittest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.bayesian_inference import BayesianInference

class TestBayesianInference(unittest.TestCase):
    def setUp(self):
        """Inicializa la red bayesiana antes de cada prueba."""
        self.bayesian_inference = BayesianInference()

    def test_infer_car_starts_with_good_battery(self):
        """Prueba la inferencia de arranque del coche con una batería buena."""
        evidence = {'Battery': 1, 'StarterMotor': 1, 'FuelSystem': 1, 'Ignition': 1}
        result = self.bayesian_inference.infer(evidence)
        self.assertEqual(result['CarStart'], 1, "El coche debería arrancar con una batería y sistema funcionales.")

    def test_infer_car_does_not_start_with_bad_battery(self):
        """Prueba la inferencia de arranque del coche con una batería mala."""
        evidence = {'Battery': 0, 'StarterMotor': 1, 'FuelSystem': 1, 'Ignition': 1}
        result = self.bayesian_inference.infer(evidence)
        self.assertEqual(result['CarStart'], 0, "El coche no debería arrancar con una batería mala.")

    def test_infer_with_partial_evidence(self):
        """Prueba la inferencia con evidencia parcial."""
        evidence = {'Battery': 1, 'StarterMotor': 1}
        result = self.bayesian_inference.infer(evidence)
        self.assertIn('CarStart', result, "El resultado debería incluir la variable 'CarStart'.")

if __name__ == "__main__":
    unittest.main()
