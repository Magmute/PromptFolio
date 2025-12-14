from typing import List

from fastapi import APIRouter

from app.utils.ticker import get_symbols

symbols_router = APIRouter(prefix="/symbols", tags=["symbols"])


@symbols_router.get("", response_model=List)
async def list_symbols():
    """Get all available stock symbols"""
    return get_symbols()