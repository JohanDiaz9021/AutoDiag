import sys
import os
import unittest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from experta import Fact
from src.chatbot import CarTroubleshooting


class TestCarTroubleshooting(unittest.TestCase):
    def setUp(self):
        """Configura un motor para pruebas."""
        self.engine = CarTroubleshooting()
        self.engine.reset()

    def test_initialization(self):
        """Prueba que el sistema se inicializa correctamente."""
        self.engine.reset()
        self.assertIsNotNone(self.engine.facts[0], "El sistema no se inicializó correctamente.")

    def test_loose_lug_nuts(self):
        """Prueba el flujo de diagnóstico cuando los tornillos de la rueda están sueltos."""
        self.engine.declare(Fact(loose_steering_or_wheel=True))
        self.engine.declare(Fact(lug_nuts_loose=True))
        self.engine.run()
        issues = [fact['issue'] for fact in self.engine.facts.values() if 'issue' in fact]
        self.assertIn("Tighten lug nuts and ensure they are not cross-threaded.", issues)

    def test_bent_part(self):
        """Prueba el diagnóstico de una parte doblada después de golpear algo."""
        self.engine.declare(Fact(loose_steering_or_wheel=True))
        self.engine.declare(Fact(lug_nuts_loose=False))
        self.engine.declare(Fact(axle_nut_loose=False))
        self.engine.declare(Fact(wheel_pull=True))
        self.engine.run()
        issues = [fact['issue'] for fact in self.engine.facts.values() if 'issue' in fact]
        self.assertIn("A bent part is likely the issue.", issues)

    def test_no_issues(self):
        """Prueba el flujo cuando no hay diagnósticos que se activen."""
        self.engine.declare(Fact(loose_steering_or_wheel=False))
        self.engine.run()
        issues = [fact['issue'] for fact in self.engine.facts.values() if 'issue' in fact]
        self.assertEqual(len(issues), 0, "No debería haber diagnósticos activados.")

    def _setup_steering_chain(self, extra_facts=None):
        self.engine.declare(Fact(loose_steering_or_wheel=True))
        self.engine.declare(Fact(lug_nuts_loose=False))
        self.engine.declare(Fact(axle_nut_loose=False))
        self.engine.declare(Fact(wheel_pull=False))
        self.engine.declare(Fact(steering_pulls=False))
        self.engine.declare(Fact(steering_hard=False))
        self.engine.declare(Fact(steering_noisy=False))
        if extra_facts:
            for k, v in extra_facts.items():
                self.engine.declare(Fact(**{k: v}))

    def test_tire_rotation_vibration(self):
        self._setup_steering_chain({'vibration_speed': True, 'tire_rotation_improves': True})
        self.engine.run()
        issues = [fact['issue'] for fact in self.engine.facts.values() if 'issue' in fact]
        self.assertIn("Rebalance the tires.", issues)

    def test_inspect_tire_damage(self):
        self._setup_steering_chain({'vibration_speed': True, 'tire_rotation_improves': False})
        self.engine.run()
        issues = [fact['issue'] for fact in self.engine.facts.values() if 'issue' in fact]
        self.assertIn("Inspect for tire damage or a bent rim. If visual inspection confirms damage, replace the tire or rim.", issues)

    def test_no_spark(self):
        """Prueba el flujo cuando no hay chispa en las bujías."""
        self.engine.declare(Fact(starter_cranks=False))
        self.engine.run()
        issues = [fact['issue'] for fact in self.engine.facts.values() if 'issue' in fact]
        self.assertIn("Check for spark to plugs.", issues)

    def test_starter_spin_issue(self):
        """Prueba el diagnóstico cuando el arrancador gira pero hay problemas con el solenoide."""
        self.engine.declare(Fact(clicks_low_voltage=True))
        self.engine.declare(Fact(starter_spin=True))
        self.engine.run()
        issues = [fact['issue'] for fact in self.engine.facts.values() if 'issue' in fact]
        self.assertIn("The solenoid may be stuck, not powered, or there may be missing teeth on the flywheel.", issues)

if __name__ == "__main__":
    unittest.main()
