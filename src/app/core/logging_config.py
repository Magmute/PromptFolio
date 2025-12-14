import logging
import logging.config
import os
from pathlib import Path

logs_dir = Path("logs")
logs_dir.mkdir(exist_ok=True)

# Logging configuration
LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "detailed": {
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            "datefmt": "%Y-%m-%d %H:%M:%S"
        },
        "simple": {
            "format": "%(levelname)s - %(message)s"
        },
        "json": {
            "format": "%(message)s"
        }
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": "INFO",
            "formatter": "detailed",
            "stream": "ext://sys.stdout"
        },
        "file": {
            "class": "logging.handlers.RotatingFileHandler",
            "level": "INFO",
            "formatter": "detailed",
            "filename": logs_dir / "mongo_operations.log",
            "maxBytes": 10485760,  # 10MB
            "backupCount": 5
        },
        "error_file": {
            "class": "logging.handlers.RotatingFileHandler",
            "level": "ERROR",
            "formatter": "detailed",
            "filename": logs_dir / "mongo_errors.log",
            "maxBytes": 10485760,  # 10MB
            "backupCount": 5
        }
    },
    "loggers": {
        "mongo_operations": {
            "level": "INFO",
            "handlers": ["console", "file", "error_file"],
            "propagate": False
        },
        "mongo_errors": {
            "level": "ERROR",
            "handlers": ["console", "error_file"],
            "propagate": False
        }
    },
    "root": {
        "level": "INFO",
        "handlers": ["console"]
    }
}

def setup_logging():
    """Setup logging configuration"""
    logging.config.dictConfig(LOGGING_CONFIG)

# Environment-based logging levels
def get_log_level():
    """Get log level from environment variable"""
    return os.getenv("LOG_LEVEL", "INFO").upper()

def is_debug_mode():
    """Check if debug mode is enabled"""
    return os.getenv("DEBUG", "false").lower() == "true"

# Update logging level based on environment
if is_debug_mode():
    LOGGING_CONFIG["handlers"]["console"]["level"] = "DEBUG"
    LOGGING_CONFIG["handlers"]["file"]["level"] = "DEBUG"
    LOGGING_CONFIG["loggers"]["mongo_operations"]["level"] = "DEBUG" 
