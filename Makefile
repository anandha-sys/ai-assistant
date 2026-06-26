.PHONY: help install run test clean dev docker-build docker-run

help:
	@echo "Available commands:"
	@echo "  make install       - Install dependencies"
	@echo "  make run           - Run the application"
	@echo "  make cli           - Run CLI interface"
	@echo "  make test          - Run tests"
	@echo "  make clean         - Clean up temporary files"
	@echo "  make dev           - Run in development mode"
	@echo "  make format        - Format code with black"
	@echo "  make lint          - Lint code with flake8"
	@echo "  make docker-build  - Build Docker image"
	@echo "  make docker-run    - Run Docker container"

install:
	pip install -r requirements.txt

run:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

cli:
	python -m app.cli

test:
	pytest tests/ -v --cov=app

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache .coverage htmlcov dist build *.egg-info

dev:
	UVICORN_RELOAD=true python -m uvicorn app.main:app --reload

format:
	black app/ tests/

lint:
	flake8 app/ tests/

mypy:
	mypy app/

docker-build:
	docker-compose build

docker-run:
	docker-compose up

docker-stop:
	docker-compose down
