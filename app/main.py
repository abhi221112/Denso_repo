"""
FastAPI Application Factory
Converted from C# ASP.NET Web API
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.routers import login_router
from app.utils.logger import setup_logger

# Initialize logger
logger = setup_logger()


def create_app() -> FastAPI:
    """
    Create and configure FastAPI application instance
    
    Returns:
        Configured FastAPI application
    """
    # Create FastAPI app
    app = FastAPI(
        title="Resolute API",
        description="Login and User Management API - Converted from ASP.NET Web API",
        version="1.0.0"
    )

    # CORS middleware configuration
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Configure this based on your requirements
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(login_router, prefix="/api/Login", tags=["Login"])

    # Global exception handler
    @app.exception_handler(Exception)
    async def global_exception_handler(request, exc):
        logger.error(f"Global exception: {str(exc)}")
        return JSONResponse(
            status_code=500,
            content={"detail": str(exc)}
        )

    # Health check endpoint
    @app.get("/health")
    async def health_check():
        return {"status": "healthy"}

    # Root endpoint
    @app.get("/")
    async def root():
        return {
            "message": "Resolute API - Login Service",
            "version": "1.0.0"
        }

    return app


# Create application instance
app = create_app()
