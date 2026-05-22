.PHONY: install lint test run

install:
	pip install -r requirements.txt

lint:
	flake8 src/
	black --check src/

run:
	python src/cli.py --help
