"""
Configuration settings for the application
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Database settings
    DB_SERVER: str = "localhost"
    DB_NAME: str = "your_database"
    DB_USER: str = "your_username"
    DB_PASSWORD: str = "your_password"
    DB_PORT: int = 1433
    DB_DRIVER: str = "ODBC Driver 17 for SQL Server"
    
    # Connection string for SQL Server
    @property
    def DATABASE_URL(self) -> str:
        # Use Windows Authentication if no username/password provided
        if not self.DB_USER or not self.DB_PASSWORD:
            return (
                f"DRIVER={{{self.DB_DRIVER}}};"
                f"SERVER={self.DB_SERVER};"
                f"DATABASE={self.DB_NAME};"
                f"Trusted_Connection=yes;"
            )
        else:
            # Use SQL Server Authentication
            return (
                f"DRIVER={{{self.DB_DRIVER}}};"
                f"SERVER={self.DB_SERVER},{self.DB_PORT};"
                f"DATABASE={self.DB_NAME};"
                f"UID={self.DB_USER};"
                f"PWD={self.DB_PASSWORD}"
            )
    
    # Application settings
    APP_NAME: str = "Resolute API"
    DEBUG: bool = True
    
    # Logging settings
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/app.log"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
