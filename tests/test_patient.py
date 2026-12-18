import unittest
from models import Patient, db

class TestPatient(unittest.TestCase):
    def setUp(self):
        self.patient = Patient(name='John Doe', age=25, gender='Male')
        db.session.add(self.patient)
        db.session.commit()

    def tearDown(self):
        db.session.delete(self.patient)
        db.session.commit()

    def test_patient_creation(self):
        self.assertEqual(self.patient.name, 'John Doe')
        self.assertEqual(self.patient.age, 25)
        self.assertEqual(self.patient.gender, 'Male')

if __name__ == '__main__':
    unittest.main()