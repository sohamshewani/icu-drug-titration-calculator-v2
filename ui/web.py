from flask import Flask, request, jsonify
from calculators import dosage_calculator, interaction_validator
from models import Patient, Drug, db
import os

app = Flask(__name__)
app.config.from_object('config')

@app.route('/api/patient', methods=['POST'])
def add_patient():
    data = request.get_json()
    patient = Patient(name=data['name'], age=data['age'], gender=data['gender'])
    drug = Drug(name=data['drug_name'], concentration=data['concentration'], units=data['units'])
    db.session.add(patient)
    db.session.add(drug)
    db.session.commit()
    return jsonify({'message': 'Patient and drug added successfully.'}), 201

@app.route('/api/patient/<string:name>', methods=['GET'])
def get_patient(name):
    patient = Patient.query.filter_by(name=name).first()
    if patient:
        return jsonify({'name': patient.name, 'age': patient.age, 'gender': patient.gender})
    else:
        return jsonify({'message': 'Patient not found.'}), 404

@app.route('/api/drug', methods=['POST'])
def add_drug():
    data = request.get_json()
    drug = Drug(name=data['name'], concentration=data['concentration'], units=data['units'])
    db.session.add(drug)
    db.session.commit()
    return jsonify({'message': 'Drug added successfully.'}), 201

@app.route('/api/drug/<string:name>', methods=['GET'])
def get_drug(name):
    drug = Drug.query.filter_by(name=name).first()
    if drug:
        return jsonify({'name': drug.name, 'concentration': drug.concentration, 'units': drug.units})
    else:
        return jsonify({'message': 'Drug not found.'}), 404

@app.route('/api/dosage', methods=['GET'])
def calculate_dosage():
    data = request.get_json()
    patient = Patient.query.filter_by(name=data['patient_name']).first()
    drug = Drug.query.filter_by(name=data['drug_name']).first()
    if patient and drug:
        try:
            dosage = dosage_calculator.calculate_dosage(patient, drug)
            return jsonify({'dosage': dosage}), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 400
    else:
        return jsonify({'message': 'Patient or drug not found.'}), 404

@app.route('/api/interactions', methods=['GET'])
def validate_interactions():
    data = request.get_json()
    patient = Patient.query.filter_by(name=data['patient_name']).first()
    drug = Drug.query.filter_by(name=data['drug_name']).first()
    if patient and drug:
        try:
            interaction_validator.validate_interactions(drug, patient)
            return jsonify({'message': 'Interactions validated.'}), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 400
    else:
        return jsonify({'message': 'Patient or drug not found.'}), 404

if __name__ == '__main__':
    app.run(debug=True)