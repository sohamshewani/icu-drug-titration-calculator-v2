from models import Patient, Drug, db

# Function to validate drug safety
def validate_safety(patient, drug):
    if patient and drug:
        # Example validation: Check if patient is allergic to drug
        if patient.allergic_to(drug):
            raise ValueError(f'{patient.name} is allergic to {drug.name}!')
        # Example validation: Check if drug interacts with other drugs
        interactions = DrugInteraction.query.filter_by(drug_id=drug.id).all()
        for interaction in interactions:
            if interaction.patient_id == patient.id:
                raise ValueError(f'{patient.name} is already taking {interaction.contraindicated_drug.name} which interacts with {drug.name}!')
    else:
        raise ValueError('Invalid patient or drug.')