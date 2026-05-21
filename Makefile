.PHONY: install lint test run docker-up docker-down smoke

install:
	python3 -m venv .venv && . .venv/bin/activate && pip install --upgrade pip && pip install -r requirements-dev.txt

lint:
	ruff check .

test:
	pytest

run:
	python run.py

docker-up:
	docker compose up --build -d

docker-down:
	docker compose down

smoke:
	bash scripts/smoke_test.sh
