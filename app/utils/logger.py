"""
Logging configuration and utilities
Replaces the SatoLib.EventNotice.EventTypes functionality
"""
import logging
import os
from datetime import datetime
from app.config.settings import settings


def setup_logger(name: str = "ResoluteAPI") -> logging.Logger:
    """
    Setup and configure logger
    
    Args:
        name: Logger name
        
    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)
    
    # Avoid adding handlers multiple times
    if logger.handlers:
        return logger
    
    logger.setLevel(getattr(logging, settings.LOG_LEVEL))
    
    # Create logs directory if it doesn't exist
    log_dir = os.path.dirname(settings.LOG_FILE)
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    # File handler
    file_handler = logging.FileHandler(settings.LOG_FILE)
    file_handler.setLevel(logging.DEBUG)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger


def log_error(logger: logging.Logger, route: str, method: str, error: Exception):
    """
    Log error with standardized format
    Replaces Login.mSatoLogger.LogMessage pattern
    
    Args:
        logger: Logger instance
        route: API route
        method: Method name
        error: Exception object
    """
    logger.error(f"ResoluteAPI :: ROUTE {route} :: {method} :: {str(error)}")
