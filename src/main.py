"""
FastAPI Order Intake System - Main Application Entry Point

This is the main entry point for the FastAPI application.
It initializes the app, configures middleware, and includes routers from feature slices.
"""

from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.shared.config.settings import get_settings
from src.shared.logging.logger import setup_logging

# Initialize settings and logging
settings = get_settings()
logger = setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """
    Lifespan context manager for startup and shutdown events.

    This runs code before the application starts and after it shuts down.
    """
    # Startup
    logger.info("Starting FastAPI Order Intake System", version="0.1.0")
    logger.info(f"Environment: {settings.ENVIRONMENT}")
    logger.info(f"Debug mode: {settings.DEBUG}")

    yield

    # Shutdown
    logger.info("Shutting down FastAPI Order Intake System")


# Create FastAPI application
app = FastAPI(
    title="Order Intake API",
    description="A modern, scalable order intake system using vertical slice architecture",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["Health"])
async def root() -> JSONResponse:
    """
    Root endpoint - API information
    """
    return JSONResponse(
        content={
            "message": "Welcome to Order Intake API",
            "version": "0.1.0",
            "docs": "/docs",
            "redoc": "/redoc",
        }
    )


@app.get("/health", tags=["Health"])
async def health_check() -> JSONResponse:
    """
    Health check endpoint for monitoring and orchestration tools
    """
    return JSONResponse(
        content={
            "status": "healthy",
            "service": "order-intake-api",
            "version": "0.1.0",
        }
    )


# TODO: Include routers from feature slices
# app.include_router(orders.router, prefix="/api/v1/orders", tags=["Orders"])
# app.include_router(customers.router, prefix="/api/v1/customers", tags=["Customers"])
# app.include_router(products.router, prefix="/api/v1/products", tags=["Products"])
# app.include_router(inventory.router, prefix="/api/v1/inventory", tags=["Inventory"])


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower(),
    )
