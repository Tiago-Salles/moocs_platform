# Makefile for Django + Postgres + Docker Compose

APP_NAME=moocs_platform
DOCKER_COMPOSE=docker compose

.PHONY: build up down restart logs shell makemigrations migrate createsuperuser populate clean start

build:
	$(DOCKER_COMPOSE) build

up:
	$(DOCKER_COMPOSE) up -d

down:
	$(DOCKER_COMPOSE) down

restart:
	$(DOCKER_COMPOSE) down
	$(DOCKER_COMPOSE) up -d

logs:
	$(DOCKER_COMPOSE) logs -f $(APP_NAME)

shell:
	$(DOCKER_COMPOSE) exec web bash

makemigrations:
	$(DOCKER_COMPOSE) exec web python manage.py makemigrations

migrate:
	$(DOCKER_COMPOSE) exec web python manage.py migrate

createsuperuser:
	$(DOCKER_COMPOSE) exec web python manage.py createsuperuser

populate:
	$(DOCKER_COMPOSE) exec web python manage.py populate_data

clean:
	$(DOCKER_COMPOSE) down -v --remove-orphans
	docker system prune -f

start: build up migrate populate
	@echo "Application is up and ready!"
