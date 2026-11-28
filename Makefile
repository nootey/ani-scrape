default: run

run:
	python -m main

lint:
	uv run ruff check . --fix

# Docker
# Targets pull the published image by default; pass build=1 to build from source instead
COMPOSE = docker compose $(if $(build),-f ./docker-compose.yaml -f ./docker-compose.build.yaml)
FETCH = $(if $(build),--build,--pull always)

docker-up:
	$(COMPOSE) up -d $(FETCH)

docker-down:
	docker compose down
