# FastAPI Order Intake System

A modern, scalable order intake system built with FastAPI using vertical slice architecture. This system provides a robust foundation for handling order processing with CRUD operations, real-time monitoring, and comprehensive testing.

## 🏗️ Architecture

This project follows **Vertical Slice Architecture** principles, organizing code by features rather than technical layers. Each feature slice contains all the code needed for that specific business capability.

### Key Features

- 🚀 **FastAPI** - Modern, fast web framework for building APIs
- 🐘 **PostgreSQL** - Robust relational database with async support
- 🔄 **Redis** - Caching and session management
- ⚡ **uv** - Ultra-fast Python package manager (10-100x faster than pip)
- 🧪 **Comprehensive Testing** - Unit, integration, and API tests
- 📊 **Monitoring** - Structured logging and health checks
- 🔒 **Security** - JWT authentication and authorization
- 🐳 **Containerized Development** - Full Docker development environment
- 📝 **API Documentation** - Auto-generated OpenAPI/Swagger docs

## 🚀 Quick Start

### Prerequisites

- Docker and Docker Compose
- VS Code with Dev Containers extension (recommended)
- Make (optional, for convenience commands)
- uv (for local development, optional - installed automatically in containers)

### Option 1: VS Code Dev Container (Recommended)

1. Clone the repository
2. Open in VS Code
3. When prompted, click "Reopen in Container"
4. Wait for the container to build and start
5. The development environment is ready! 🎉

### Option 2: Docker Compose

```bash
# Clone the repository
git clone <repository-url>
cd order-intake-api

# Start the development environment
make dev
# or
docker-compose -f docker-compose.dev.yml up --build

# The API will be available at http://localhost:8000
```

## 📁 Project Structure

```
order-intake-api/
├── .devcontainer/              # VS Code dev container configuration
│   └── devcontainer.json
├── src/                        # Application source code
│   ├── orders/                 # Orders feature slice
│   ├── customers/              # Customers feature slice
│   ├── products/               # Products feature slice
│   ├── inventory/              # Inventory feature slice
│   ├── shared/                 # Shared utilities and infrastructure
│   │   ├── database/           # Database configuration and models
│   │   ├── auth/               # Authentication and authorization
│   │   ├── logging/            # Logging configuration
│   │   └── config/             # Application configuration
│   └── main.py                 # FastAPI application entry point
├── tests/                      # Test suite
│   ├── unit/                   # Unit tests
│   ├── integration/            # Integration tests
│   └── api/                    # API endpoint tests
├── scripts/                    # Development and deployment scripts
├── migrations/                 # Database migrations (Alembic)
├── docker-compose.dev.yml      # Development environment
├── Dockerfile.dev              # Development container
├── pyproject.toml              # Python dependencies and configuration
├── Makefile                    # Development commands
└── README.md                   # This file
```

## 🛠️ Development Commands

The project includes a comprehensive Makefile with common development tasks:

```bash
# Show all available commands
make help

# Development environment
make dev                # Start development environment
make dev-detached      # Start in background
make dev-stop          # Stop development environment
make logs              # Show logs
make shell             # Open shell in app container

# Code quality
make test              # Run tests with coverage
make lint              # Run linting (flake8, mypy)
make format            # Format code (black, isort)
make security-check    # Run security checks

# Database operations
make migrate           # Run database migrations
make migrate-create MESSAGE="description"  # Create new migration
make db-shell          # Open PostgreSQL shell
make seed-db           # Seed database with sample data

# Installation and setup
make install           # Install dependencies locally (for IDE support)
make install-uv        # Install uv package manager
make sync              # Sync dependencies using uv
make install-pre-commit # Install pre-commit hooks

# Cleanup
make clean             # Clean up containers and volumes
make clean-all         # Clean up everything including images
```

## 🌐 Available Services

When the development environment is running, the following services are available:

| Service | URL | Description |
|---------|-----|-------------|
| FastAPI App | http://localhost:8000 | Main application |
| API Docs (Swagger) | http://localhost:8000/docs | Interactive API documentation |
| API Docs (ReDoc) | http://localhost:8000/redoc | Alternative API documentation |
| pgAdmin | http://localhost:5050 | Database administration |
| Mailhog | http://localhost:8025 | Email testing interface |
| PostgreSQL | localhost:5432 | Database (direct connection) |
| Redis | localhost:6379 | Cache and sessions |

### Default Credentials

- **pgAdmin**: admin@example.com / admin
- **PostgreSQL**: postgres / postgres
- **Database**: order_intake_db

## 🧪 Testing

The project includes comprehensive testing with pytest:

```bash
# Run all tests
make test

# Run specific test categories
make api-test          # API endpoint tests
pytest tests/unit/     # Unit tests only
pytest tests/integration/  # Integration tests only

# Run tests with coverage
pytest --cov=src --cov-report=html

# Run tests in watch mode
make test-watch
```

## 📊 Code Quality

The project enforces code quality through:

- **Black** - Code formatting
- **isort** - Import sorting
- **flake8** - Linting
- **mypy** - Type checking
- **bandit** - Security analysis
- **pre-commit** - Git hooks for quality checks

```bash
# Format code
make format

# Check code quality
make lint

# Run security checks
make security-check

# Install pre-commit hooks
make install-pre-commit
```

## ⚡ Package Management with uv

This project uses [uv](https://github.com/astral-sh/uv) for ultra-fast Python package management:

### Benefits of uv
- **10-100x faster** than pip for dependency resolution and installation
- **Better dependency resolution** - More reliable than pip
- **Drop-in replacement** - Compatible with pip and existing workflows
- **Modern tooling** - Built in Rust for performance and reliability

### Local Development with uv
```bash
# Install uv (if not already installed)
make install-uv

# Install project dependencies
make install

# Sync dependencies (recommended for development)
make sync

# Add a new dependency
uv add fastapi-users

# Add a development dependency
uv add --dev pytest-xdist
```

## 🗄️ Database

The system uses PostgreSQL with the following features:

- **Async SQLAlchemy** - Modern async ORM
- **Alembic** - Database migrations
- **Schema-based organization** - Each feature has its own schema
- **Audit logging** - Automatic change tracking
- **UUID primary keys** - Better for distributed systems

### Database Schemas

- `orders` - Order management
- `customers` - Customer information
- `products` - Product catalog
- `inventory` - Stock management
- `notifications` - System notifications
- `audit` - Change tracking and audit logs

## 🔒 Security

Security features include:

- JWT-based authentication
- Password hashing with bcrypt
- CORS configuration
- SQL injection prevention
- Input validation with Pydantic
- Security headers
- Rate limiting (planned)

## 📝 API Documentation

The API is fully documented using OpenAPI 3.0:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

All endpoints include:
- Request/response schemas
- Example payloads
- Error responses
- Authentication requirements

## 🚀 Deployment

### Production Deployment

1. Create production environment file:
   ```bash
   cp .env.example .env.production
   # Edit .env.production with production values
   ```

2. Build production image:
   ```bash
   docker build -f Dockerfile.prod -t order-intake-api:latest .
   ```

3. Deploy using your preferred method (Docker Swarm, Kubernetes, etc.)

### Environment Variables

Key environment variables for production:

- `DATABASE_URL` - PostgreSQL connection string
- `SECRET_KEY` - JWT signing key (generate a secure random key)
- `CORS_ORIGINS` - Allowed CORS origins
- `LOG_LEVEL` - Logging level (INFO for production)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Run tests: `make test`
5. Run code quality checks: `make lint format`
6. Commit your changes: `git commit -m 'feat: add amazing feature'`
7. Push to the branch: `git push origin feature/amazing-feature`
8. Open a Pull Request

### Commit Convention

This project uses [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` - New features
- `fix:` - Bug fixes
- `docs:` - Documentation changes
- `style:` - Code style changes
- `refactor:` - Code refactoring
- `test:` - Test additions or changes
- `chore:` - Maintenance tasks

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you encounter any issues or have questions:

1. Check the [documentation](http://localhost:8000/docs) when running locally
2. Review the logs: `make logs`
3. Open an issue on GitHub
4. Check the development container logs in VS Code

## 🎯 Roadmap

- [ ] Authentication and authorization
- [ ] Order processing workflows
- [ ] Real-time notifications
- [ ] Payment integration
- [ ] Inventory management
- [ ] Reporting and analytics
- [ ] API rate limiting
- [ ] Caching strategies
- [ ] Performance monitoring
- [ ] Kubernetes deployment manifests 