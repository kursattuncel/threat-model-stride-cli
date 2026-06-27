import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from threat_model_stride.cli import generate_register


class ThreatModelTests(unittest.TestCase):
    def test_generates_six_stride_entries_per_flow(self):
        register = generate_register({"data_flows": [{"source": "a", "destination": "b", "data": "token"}]})
        self.assertEqual(len(register), 6)
        self.assertEqual(register[0]["flow"], "a -> b")


if __name__ == "__main__":
    unittest.main()
