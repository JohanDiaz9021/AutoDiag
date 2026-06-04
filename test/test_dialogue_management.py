import sys
import os
import unittest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.dialogue_management import DialogueManager

class TestDialogueManager(unittest.TestCase):
    def setUp(self):
        """Inicializa el gestor de diálogo antes de cada prueba."""
        self.dialogue_manager = DialogueManager()

    def test_log_conversation(self):
        """Prueba que un mensaje y respuesta se registren correctamente."""
        self.dialogue_manager.log_conversation("Hola", "Hola, ¿en qué puedo ayudarte?")
        log = self.dialogue_manager.get_conversation_log()
        self.assertEqual(len(log), 1, "El registro de la conversación debería contener un mensaje.")
        self.assertEqual(log[0], ("Hola", "Hola, ¿en qué puedo ayudarte?"))

    def test_empty_conversation_log(self):
        """Prueba que el log de la conversación esté vacío inicialmente."""
        log = self.dialogue_manager.get_conversation_log()
        self.assertEqual(len(log), 0, "El registro de la conversación debería estar vacío inicialmente.")

if __name__ == "__main__":
    unittest.main()
