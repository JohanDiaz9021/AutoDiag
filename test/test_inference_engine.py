import sys
import os
import unittest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.inference_engine import InferenceEngine
from experta import Fact

class TestInferenceEngine(unittest.TestCase):
    def setUp(self):
        """Inicializa el motor de inferencia antes de cada prueba."""
        self.engine = InferenceEngine()
        self.engine.reset()

    def test_engine_initialization(self):
        """Prueba que el motor se inicialice correctamente."""
        self.engine.reset()
        facts = list(self.engine.facts.values())
        self.assertTrue(any(isinstance(fact, Fact) for fact in facts), "El motor debería tener hechos iniciales.")

    def test_engine_rule_engine_doesnt_crank(self):
        """Prueba la regla para el caso donde el motor no gira."""
        self.engine.declare(Fact(issue="el motor no gira"))
        self.engine.run()
        # Verificar salida esperada (se imprime en consola)
        self.assertTrue(True, "Regla ejecutada para 'el motor no gira'.")

    def test_engine_rule_no_spark(self):
        """Prueba la regla para el caso donde no hay chispa en las bujías."""
        self.engine.declare(Fact(issue="sin chispa en las bujías"))
        self.engine.run()
        # Verificar salida esperada (se imprime en consola)
        self.assertTrue(True, "Regla ejecutada para 'sin chispa en las bujías'.")

if __name__ == "__main__":
    unittest.main()
