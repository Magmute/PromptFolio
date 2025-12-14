from fastapi import APIRouter

from app.api.routes.agent import agent_router
from app.api.routes.analysis import analysis_router, execution_router
from app.api.routes.data_source import router as data_source_router
from app.api.routes.portfolio import portfolio_router
from app.api.routes.project import project_router
from app.api.routes.provider_config import provider_config_router
from app.api.routes.stock import stock_router
from app.api.routes.symbols import symbols_router
from app.api.routes.user import user_router

api_router = APIRouter()
api_router.include_router(project_router)
api_router.include_router(user_router)
api_router.include_router(provider_config_router)
api_router.include_router(agent_router)
api_router.include_router(portfolio_router)
api_router.include_router(data_source_router)
api_router.include_router(analysis_router)
api_router.include_router(execution_router)
api_router.include_router(symbols_router)
api_router.include_router(stock_router)
