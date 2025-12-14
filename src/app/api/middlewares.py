from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.config import settings
from app.utils.logger import MongoLogger

class UserContextMiddleware(BaseHTTPMiddleware):
    """Middleware to set user context for MongoDB operations"""
    
    async def dispatch(self, request: Request, call_next):
        token = MongoLogger.set_current_user_id("system")
        
        try:
            if hasattr(request.state, 'user'):
                user_id = str(request.state.user._id) if hasattr(request.state.user, '_id') else None
                if user_id:
                    MongoLogger.set_current_user_id(user_id)
            
            response = await call_next(request)
            return response
        finally:
            MongoLogger.set_current_user_id(token)

def register_middlewares(app: FastAPI) -> None:
    """Register all middlewares"""
    
    app.add_middleware(UserContextMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.all_cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

