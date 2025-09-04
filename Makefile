# Makefile для travelkit

.PHONY: test lint format coverage docs tox pyroma help

help:
	@echo "Available targets:"
	@echo "  test      - Run tests using pytest"
	@echo "  lint      - Run linters (flake8, pylint, mypy)"
	@echo "  format    - Format code using isort and black"
	@echo "  coverage  - Run tests with coverage report"
	@echo "  docs      - Generate documentation using Sphinx"
	@echo "  tox       - Run tests via tox"
	@echo "  pyroma    - Check package quality using pyroma"
	@echo "  help      - Show this help message"

test:
	poetry run pytest

lint:
	poetry run flake8 travelkit tests
	poetry run pylint travelkit tests
	poetry run mypy travelkit tests

format:
	poetry run isort travelkit tests
	poetry run black --config pyproject.toml travelkit tests

coverage:
	poetry run pytest --cov=travelkit tests/

docs:
	poetry run sphinx-build -b html docs/source docs/build

tox:
	poetry run tox

pyroma:
	poetry run pyroma .