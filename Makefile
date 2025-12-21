# Makefile для travelkit

.PHONY: test lint format coverage docs tox pyroma build dist clean help

help:
	@echo "Available targets:"
	@echo "  test      - Run tests using pytest"
	@echo "  lint      - Run linters (flake8, pylint, mypy)"
	@echo "  format    - Format code using isort and black"
	@echo "  coverage  - Run tests with coverage report"
	@echo "  docs      - Generate documentation using Sphinx"
	@echo "  tox       - Run tests via tox"
	@echo "  pyroma    - Check package quality using pyroma"
	@echo "  build     - Build distribution packages using poetry"
	@echo "  dist      - Build and show distribution info"
	@echo "  clean     - Clean build artifacts"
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

build:
	poetry build

dist: build
	@echo "Distribution packages created:"
	@ls -la dist/

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf travelkit.egg-info/
	rm -rf __pycache__/
	rm -rf travelkit/__pycache__/
	rm -rf travelkit/io/__pycache__/
	rm -rf travelkit/io/query/__pycache__/
	rm -rf tests/__pycache__/