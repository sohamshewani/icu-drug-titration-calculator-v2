import click
from calculators import dosage_calculator, interaction_validator
from models import Patient, Drug, db

@click.group()
def cli():
    pass

@click.command()
@click.argument('patient_name')
@click.argument('drug_name')
@click.option('--age', default=50)
@click.option('--gender', default='Male')
@click.option('--concentration', default=10.0)
@click.option('--units', default='mg/L')
def add_patient(patient_name, drug_name, age, gender, concentration, units):
    patient = Patient(name=patient_name, age=age, gender=gender)
    drug = Drug(name=drug_name, concentration=concentration, units=units)
    db.session.add(patient)
    db.session.add(drug)
    db.session.commit()
    click.echo(f'Added patient {patient.name} and drug {drug.name}')

@click.command()
def list_patients():
    patients = Patient.query.all()
    for patient in patients:
        click.echo(f'{patient.name} - {patient.age} - {patient.gender}')

@click.command()
def list_drugs():
    drugs = Drug.query.all()
    for drug in drugs:
        click.echo(f'{drug.name} - {drug.concentration} - {drug.units}')

@click.command()
@click.argument('patient_name')
@click.argument('drug_name')
def calculate_dosage(patient_name, drug_name):
    patient = Patient.query.filter_by(name=patient_name).first()
    drug = Drug.query.filter_by(name=drug_name).first()
    if patient and drug:
        try:
            dosage = dosage_calculator.calculate_dosage(patient, drug)
            click.echo(f'Dosage for {patient_name} and {drug_name}: {dosage}')
        except Exception as e:
            click.echo(f'Error calculating dosage: {str(e)}')
    else:
        click.echo('Patient or drug not found.')

@click.command()
@click.argument('patient_name')
@click.argument('drug_name')
def validate_interactions(patient_name, drug_name):
    patient = Patient.query.filter_by(name=patient_name).first()
    drug = Drug.query.filter_by(name=drug_name).first()
    if patient and drug:
        try:
            interaction_validator.validate_interactions(drug, patient)
            click.echo(f'Interactions validated for {patient_name} and {drug_name}')
        except Exception as e:
            click.echo(f'Error validating interactions: {str(e)}')
    else:
        click.echo('Patient or drug not found.')

cli.add_command(add_patient)
cli.add_command(list_patients)
cli.add_command(list_drugs)
cli.add_command(calculate_dosage)
cli.add_command(validate_interactions)

if __name__ == '__main__':
    cli()