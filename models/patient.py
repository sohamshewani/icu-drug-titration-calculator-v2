from datetime import datetime
from models import db
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import validates

# Base class for patient model
class Patient(db.Model):
    __tablename__ = 'patients'

    @declared_attr
class __mapper_args__(cls):
        polymorphic_on = 'patient_type'
        polymorphic_identity = 'patient'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    admission_date = db.Column(db.Date, default=datetime.utcnow)

    @validates('name', 'age', 'gender')
    def validate_fields(self, key, value):
        if key == 'age' and value <= 0:
            raise ValueError('Age must be a positive integer.')
        return value

    def __repr__(self):
        return f'<Patient {self.name} {self.age} {self.gender}>'