all: build

build: ui/web.py ui/cli.py models/patient.py models/drug.py models/safety_validation.py calculators/dosage_calculator.py calculators/interaction_validator.py tests/test_runner.py
	make python-build

python-build:
	python3 -m venv venv
	. venv/bin/activate
	pip install -r requirements.txt
	make test

run-cli:
	. venv/bin/activate
	python3 ui/cli.py

run-web:
	. venv/bin/activate
	python3 ui/web.py

unit-test:
	. venv/bin/activate
	pytest -v tests/

integration-test:
	. venv/bin/activate
	pytest -v --integration tests/
