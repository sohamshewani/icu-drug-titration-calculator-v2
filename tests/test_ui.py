import unittest
from ui import cli, web

class TestCLI(unittest.TestCase):
    def test_add_patient(self):
        result = cli.main(['add_patient', 'Alice', '20', 'Female'])
        self.assertEqual(result.exit_code, 0)
        self.assertIn('Added patient Alice and drug', result.output)

    def test_calculate_dosage(self):
        result = cli.main(['calculate_dosage', 'Alice', 'Amoxicillin'])
        self.assertEqual(result.exit_code, 0)
        self.assertIn('Dosage for Alice and Amoxicillin:', result.output)

    def test_validate_interactions(self):
        result = cli.main(['validate_interactions', 'Alice', 'Amoxicillin'])
        self.assertEqual(result.exit_code, 0)
        self.assertIn('Interactions validated for Alice and Amoxicillin', result.output)

if __name__ == '__main__':
    unittest.main()