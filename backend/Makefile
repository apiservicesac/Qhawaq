.PHONY: install start start-gis stop backup check-backup database lint format format-check typecheck test check

install:
	uv sync

start:
	docker compose up --build --wait

start-gis:
	docker compose --profile gis up --build --wait geoserver
	docker compose --profile gis run --rm layers

stop:
	docker compose --profile gis down

backup:
	docker compose run --rm backup once

check-backup:
	docker compose run --rm --entrypoint sh backup /deploy/check_backup.sh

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
