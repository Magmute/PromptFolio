import logging
import json
from datetime import datetime
from typing import Any, Dict, Optional
from functools import wraps
import time
import asyncio
from contextvars import ContextVar

from app.core.logging_config import setup_logging

# Setup logging configuration
setup_logging()

# Create logger for MongoDB operations
mongo_logger = logging.getLogger('mongo_operations')
mongo_logger.setLevel(logging.INFO)

# Context variable to store current user_id
current_user_id: ContextVar[Optional[str]] = ContextVar('current_user_id', default=None)

class MongoLogger:
    """Logger for MongoDB operations with structured logging"""
    
    @staticmethod
    def get_current_user_id() -> Optional[str]:
        """Get current user ID from context"""
        try:
            return current_user_id.get()
        except LookupError:
            return None
    
    @staticmethod
    def set_current_user_id(user_id: Optional[str]) -> None:
        """Set current user ID in context"""
        current_user_id.set(user_id)
    
    @staticmethod
    def log_operation(
        operation: str,
        collection: str,
        filter_query: Optional[Dict] = None,
        update_data: Optional[Dict] = None,
        insert_data: Optional[Dict] = None,
        result: Optional[Any] = None,
        error: Optional[str] = None,
        execution_time: Optional[float] = None
    ):
        """Log MongoDB operation with structured data"""
        user_id = MongoLogger.get_current_user_id()
        
        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "operation": operation,
            "collection": collection,
            "user_id": user_id,
            "execution_time_ms": round(execution_time * 1000, 2) if execution_time else None
        }
        
        if filter_query:
            log_data["filter"] = filter_query
        if update_data:
            log_data["update_data"] = update_data
        if insert_data:
            log_data["insert_data"] = insert_data
        if result:
            log_data["result"] = result
        if error:
            log_data["error"] = error
            
        if error:
            mongo_logger.error(f"MongoDB {operation} failed: {json.dumps(log_data, default=str)}")
        else:
            mongo_logger.info(f"MongoDB {operation}: {json.dumps(log_data, default=str)}")
    
    @staticmethod
    def log_query(collection: str, filter_query: Dict, result_count: int, execution_time: float):
        """Log query operations"""
        MongoLogger.log_operation(
            operation="QUERY",
            collection=collection,
            filter_query=filter_query,
            result={"count": result_count},
            execution_time=execution_time
        )
    
    @staticmethod
    def log_insert(collection: str, insert_data: Dict, inserted_id: str, execution_time: float):
        """Log insert operations"""
        MongoLogger.log_operation(
            operation="INSERT",
            collection=collection,
            insert_data=insert_data,
            result={"inserted_id": str(inserted_id)},
            execution_time=execution_time
        )
    
    @staticmethod
    def log_update(collection: str, filter_query: Dict, update_data: Dict, modified_count: int, execution_time: float):
        """Log update operations"""
        MongoLogger.log_operation(
            operation="UPDATE",
            collection=collection,
            filter_query=filter_query,
            update_data=update_data,
            result={"modified_count": modified_count},
            execution_time=execution_time
        )
    
    @staticmethod
    def log_delete(collection: str, filter_query: Dict, deleted_count: int, execution_time: float):
        """Log delete operations"""
        MongoLogger.log_operation(
            operation="DELETE",
            collection=collection,
            filter_query=filter_query,
            result={"deleted_count": deleted_count},
            execution_time=execution_time
        )
    
    @staticmethod
    def log_error(operation: str, collection: str, error: str, filter_query: Optional[Dict] = None):
        """Log MongoDB errors"""
        MongoLogger.log_operation(
            operation=operation,
            collection=collection,
            filter_query=filter_query,
            error=error
        )

def with_user_context(user_id: Optional[str]):
    """Decorator to set user context for MongoDB operations"""
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Set user context
            token = MongoLogger.set_current_user_id(user_id)
            try:
                return await func(*args, **kwargs)
            finally:
                # Restore previous context
                current_user_id.reset(token)
        return wrapper
    return decorator 