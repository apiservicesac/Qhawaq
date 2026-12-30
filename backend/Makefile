.PHONY: install start stop database lint format format-check typecheck test check

install:
	uv sync

start:
	docker compose up --build --wait

stop:
	docker compose down

database:
	docker compose up --wait database

lint:
	uv run ruff check src tests

format:
	uv run ruff format src tests

format-check:
	uv run ruff format --check src tests

typecheck:
	uv run basedpyright src tests

test: database
	uv run pytest -q

check: lint format-check typecheck test
