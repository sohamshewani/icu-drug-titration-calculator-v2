import unittest
from calculators import dosage_calculator, interaction_validator
from models import Patient, Drug, db

class TestDosageCalculator(unittest.TestCase):
    def setUp(self):
        self.patient = Patient(name='John Doe', age=25, gender='Male')
        self.drug = Drug(name='Amoxicillin', concentration=500.0, units='mg/L')
        db.session.add(self.patient)
        db.session.add(self.drug)
        db.session.commit()

    def tearDown(self):
        db.session.delete(self.patient)
        db.session.delete(self.drug)
        db.session.commit()

    def test_dosage_calculation(self):
        try:
            dosage = dosage_calculator.calculate_dosage(self.patient, self.drug)
            self.assertIsNotNone(dosage)
        except Exception as e:
            self.fail(f'Dosage calculation failed: {str(e)}')

class TestInteractionValidator(unittest.TestCase):
    def setUp(self):
        self.patient = Patient(name='John Doe', age=25, gender='Male')
        self.drug1 = Drug(name='Amoxicillin', concentration=500.0, units='mg/L')
        self.drug2 = Drug(name='Ibuprofen', concentration=200.0, units='mg/L')
        db.session.add(self.patient)
        db.session.add(self.drug1)
        db.session.add(self.drug2)
        db.session.commit()

    def tearDown(self):
        db.session.delete(self.patient)
        db.session.delete(self.drug1)
        db.session.delete(self.drug2)
        db.session.commit()

    def test_interaction_validation(self):
        try:
            interaction_validator.validate_interactions(self.drug1, self.patient)
        except ValueError as e:
            self.fail(f'Interaction validation failed: {str(e)}')

if __name__ == '__main__':
    unittest.main()