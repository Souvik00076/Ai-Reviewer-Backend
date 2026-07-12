VENV = .venv
PIP = $(VENV)/bin/pip

.PHONY: install up down logs listen

install:
	python3 -m venv $(VENV)
	$(PIP) install -r requirements.txt

up:
	docker compose up --build

down:
	docker compose down

logs:
	docker compose logs -f api

listen:
	hookdeck listen 8000 github
