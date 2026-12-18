from sqlalchemy import Column, Integer, String, Float, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from models import db

# Base class for drug model
class Drug(db.Model):
    __tablename__ = 'drugs'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    concentration = Column(Float, nullable=False)
    units = Column(String(10), nullable=False)

    interactions = relationship('DrugInteraction', back_populates='drug')

    def __repr__(self):
        return f'<Drug {self.name} {self.concentration} {self.units}>'