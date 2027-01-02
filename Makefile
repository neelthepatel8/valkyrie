# Backend (Python)
VENV := engine/.venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip
REQ := engine/requirements.txt

# Frontend (Vite)
UI_DIR := ui
NPM := npm --prefix $(UI_DIR)

.PHONY: install install-engine install-ui run run-engine run-ui test add-engine add-ui

# --- Setup & Installation ---
install: install-engine install-ui

install-engine:
	@if [ ! -d "$(VENV)" ]; then \
		echo "Creating virtual environment in $(VENV)..."; \
		python3 -m venv $(VENV); \
	elif [ -n "$$VIRTUAL_ENV" ]; then \
		echo "Already running inside active venv: $$VIRTUAL_ENV"; \
	else \
		echo "Venv already exists at $(VENV) (not currently active in your shell)."; \
	fi
	@if [ -f "$(REQ)" ]; then \
		echo "Installing Python dependencies from $(REQ)..."; \
		$(PIP) install -r $(REQ); \
	else \
		echo "No $(REQ) found, creating a fresh one..."; \
		$(PIP) freeze > $(REQ); \
	fi

install-ui:
	@if [ ! -d "$(UI_DIR)/node_modules" ]; then \
		echo "Installing UI dependencies in $(UI_DIR)/..."; \
		$(NPM) install; \
	else \
		echo "$(UI_DIR)/node_modules already exists (run 'npm --prefix $(UI_DIR) install' manually if package.json changed)."; \
	fi

# --- Add Dependencies ---
# Usage:
#   make add-engine websockets fastapi
#   make add-ui lucide-react
add-engine:
	@if [ -z "$(filter-out $@,$(MAKECMDGOALS))" ]; then \
		echo "Usage: make add-engine <package1> [package2 ...]"; \
		exit 1; \
	fi
	@if [ ! -d "$(VENV)" ]; then \
		echo "Venv missing — creating $(VENV) first..."; \
		python3 -m venv $(VENV); \
	fi
	$(PIP) install $(filter-out $@,$(MAKECMDGOALS))
	$(PIP) freeze > $(REQ)
	@echo "Updated $(REQ)"

add-ui:
	@if [ -z "$(filter-out $@,$(MAKECMDGOALS))" ]; then \
		echo "Usage: make add-ui <package1> [package2 ...]"; \
		exit 1; \
	fi
	$(NPM) install $(filter-out $@,$(MAKECMDGOALS))

# Swallow extra CLI arguments so Make doesn't treat package names as targets
%:
	@:

# --- Running Services ---
run:
	@$(PYTHON) scripts/dev.py both

run-engine:
	@$(PYTHON) scripts/dev.py engine

run-ui:
	@$(PYTHON) scripts/dev.py ui

# --- Testing ---
test:
	$(PYTHON) -m unittest discover -s engine/tests -v
