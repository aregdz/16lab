import json
from pathlib import Path
import unittest

class ConfigTests(unittest.TestCase):
    def test_world_exists(self):
        text = Path("worlds/square.wbt").read_text()
        self.assertIn("E-puck", text)
        self.assertIn('controller "square_controller"', text)
    def test_supervisor_exists(self):
        self.assertIn("supervisor TRUE", Path("worlds/square.wbt").read_text())
    def test_controller_square(self):
        text = Path("controllers/square_controller/square_controller.py").read_text()
        self.assertIn("range(4)", text)
        self.assertIn("SIDE_METERS = 0.25", text)

if __name__ == "__main__":
    unittest.main()
