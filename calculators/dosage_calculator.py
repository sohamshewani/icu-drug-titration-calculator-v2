from models import Patient, Drug, db
from config import API_KEY
import requests

# Function to calculate dosage
def calculate_dosage(patient: Patient, drug: Drug):
    if patient and drug:
        url = f'https://api.example.com/dosage?patient={patient.name}&drug={drug.name}&api_key={API_KEY}'
        response = requests.get(url)
        if response.status_code == 200:
            dosage = response.json()['dosage']
            return dosage
        else:
            raise Exception('Failed to retrieve dosage from API.')
    else:
        raise ValueError('Invalid patient or drug.')