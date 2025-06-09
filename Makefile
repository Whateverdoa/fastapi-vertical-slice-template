.PHONY: help dev build up down logs shell test lint format clean install migrate

# Default target
help: ## Show this help message
	@echo "FastAPI Order Intake Development Commands"
	@echo "========================================"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

# Development commands
dev: ## Start development environment
	docker-compose -f docker-compose.dev.yml up --build

dev-detached: ## Start development environment in background
	docker-compose -f docker-compose.dev.yml up --build -d

dev-logs: ## Show development logs
	docker-compose -f docker-compose.dev.yml logs -f

dev-stop: ## Stop development environment
	docker-compose -f docker-compose.dev.yml down

dev-restart: ## Restart development environment
	docker-compose -f docker-compose.dev.yml restart

# Container management
build: ## Build development containers
	docker-compose -f docker-compose.dev.yml build

up: ## Start services without building
	docker-compose -f docker-compose.dev.yml up

down: ## Stop and remove containers
	docker-compose -f docker-compose.dev.yml down -v

logs: ## Show logs for all services
	docker-compose -f docker-compose.dev.yml logs -f

shell: ## Open shell in the app container
	docker-compose -f docker-compose.dev.yml exec app bash

db-shell: ## Open PostgreSQL shell
	docker-compose -f docker-compose.dev.yml exec db psql -U postgres -d order_intake_db

redis-shell: ## Open Redis CLI
	docker-compose -f docker-compose.dev.yml exec redis redis-cli

# Code quality
test: ## Run tests
	docker-compose -f docker-compose.dev.yml exec app pytest tests/ -v --cov=src --cov-report=html

test-watch: ## Run tests in watch mode
	docker-compose -f docker-compose.dev.yml exec app pytest-watch tests/

lint: ## Run linting
	docker-compose -f docker-compose.dev.yml exec app flake8 src tests
	docker-compose -f docker-compose.dev.yml exec app mypy src

format: ## Format code
	docker-compose -f docker-compose.dev.yml exec app black src tests
	docker-compose -f docker-compose.dev.yml exec app isort src tests

format-check: ## Check code formatting
	docker-compose -f docker-compose.dev.yml exec app black --check src tests
	docker-compose -f docker-compose.dev.yml exec app isort --check-only src tests

# Database operations
migrate: ## Run database migrations
	docker-compose -f docker-compose.dev.yml exec app alembic upgrade head

migrate-create: ## Create new migration (usage: make migrate-create MESSAGE="description")
	docker-compose -f docker-compose.dev.yml exec app alembic revision --autogenerate -m "$(MESSAGE)"

migrate-downgrade: ## Downgrade database by one migration
	docker-compose -f docker-compose.dev.yml exec app alembic downgrade -1

migrate-history: ## Show migration history
	docker-compose -f docker-compose.dev.yml exec app alembic history

# Installation and setup
install: ## Install dependencies locally (for IDE support)
	uv pip install -e ".[dev,test]"

install-uv: ## Install uv package manager
	curl -LsSf https://astral.sh/uv/install.sh | sh

sync: ## Sync dependencies using uv
	uv sync --dev

install-pre-commit: ## Install pre-commit hooks
	pre-commit install

# Cleanup
clean: ## Clean up containers and volumes
	docker-compose -f docker-compose.dev.yml down -v --rmi all
	docker system prune -f

clean-all: ## Clean up everything including images
	docker-compose -f docker-compose.dev.yml down -v --rmi all
	docker system prune -af
	docker volume prune -f

# Monitoring and debugging
ps: ## Show running containers
	docker-compose -f docker-compose.dev.yml ps

top: ## Show container resource usage
	docker-compose -f docker-compose.dev.yml top

stats: ## Show container statistics
	docker stats

# API testing
api-test: ## Run API tests using pytest
	docker-compose -f docker-compose.dev.yml exec app pytest tests/api/ -v

api-docs: ## Open API documentation
	@echo "API Documentation available at:"
	@echo "  Swagger UI: http://localhost:8000/docs"
	@echo "  ReDoc:      http://localhost:8000/redoc"

# Development utilities
seed-db: ## Seed database with sample data
	docker-compose -f docker-compose.dev.yml exec app python scripts/seed_database.py

backup-db: ## Backup database
	docker-compose -f docker-compose.dev.yml exec db pg_dump -U postgres order_intake_db > backup_$(shell date +%Y%m%d_%H%M%S).sql

restore-db: ## Restore database (usage: make restore-db FILE=backup.sql)
	docker-compose -f docker-compose.dev.yml exec -T db psql -U postgres order_intake_db < $(FILE)

# Security
security-check: ## Run security checks
	docker-compose -f docker-compose.dev.yml exec app safety check
	docker-compose -f docker-compose.dev.yml exec app bandit -r src/

# Performance
profile: ## Run performance profiling
	docker-compose -f docker-compose.dev.yml exec app python -m cProfile -o profile.stats scripts/profile_app.py

# Documentation
docs: ## Generate documentation
	docker-compose -f docker-compose.dev.yml exec app sphinx-build -b html docs/ docs/_build/html 