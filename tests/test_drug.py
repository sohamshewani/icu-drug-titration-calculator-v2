import unittest
from models import Drug, db

class TestDrug(unittest.TestCase):
    def setUp(self):
        self.drug = Drug(name='Amoxicillin', concentration=500.0, units='mg/L')
        db.session.add(self.drug)
        db.session.commit()

    def tearDown(self):
        db.session.delete(self.drug)
        db.session.commit()

    def test_drug_creation(self):
        self.assertEqual(self.drug.name, 'Amoxicillin')
        self.assertEqual(self.drug.concentration, 500.0)
        self.assertEqual(self.drug.units, 'mg/L')

if __name__ == '__main__':
    unittest.main()