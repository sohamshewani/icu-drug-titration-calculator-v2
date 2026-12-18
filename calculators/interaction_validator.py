from models import DrugInteraction, db

# Function to validate drug interactions
def validate_interactions(drug: Drug, patient: Patient):
    if patient and drug:
        interactions = DrugInteraction.query.filter_by(drug_id=drug.id).all()
        for interaction in interactions:
            if interaction.patient_id == patient.id:
                raise ValueError(f'{patient.name} is already taking {interaction.contraindicated_drug.name} which interacts with {drug.name}!')
    else:
        raise ValueError('Invalid patient or drug.')