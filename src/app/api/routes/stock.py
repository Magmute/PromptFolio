from typing import List

from fastapi import APIRouter, BackgroundTasks, HTTPException

import app.api.crud as crud
from app.api.deps import (
    AuthorizedProjectDep,
    AuthorizedWatchStockDep,
    PagerDep,
    UserDep,
)
from app.api.schemes import AnalysisTaskPublic, WatchStockCreate, WatchStockPublic
from tools.api import get_price_snapshot

stock_router = APIRouter(prefix="/projects/{project_id}/stocks", tags=["stocks"])


@stock_router.get("", response_model=List[WatchStockPublic])
async def list_watch_stock(*, pager: PagerDep, project: AuthorizedProjectDep):
    watchStockPublic = []
    stocks = await crud.get_watch_stocks(
        filter={"project_id": str(project.id)}, pager=pager
    )
    for i in stocks:
        price_info = get_price_snapshot(i.symbol)
        public_stock = WatchStockPublic(**i.model_dump())
        public_stock.price = price_info.get("price", 0.0)
        public_stock.change = price_info.get("day_change_percent", 0.0)
        watchStockPublic.append(public_stock)
    return watchStockPublic


@stock_router.post("", response_model=WatchStockPublic)
async def create_watch_stock(
    *, watch_stock_in: WatchStockCreate, user: UserDep, project: AuthorizedProjectDep
):
    watch_stock_data = watch_stock_in.model_dump()
    watch_stock_data["project_id"] = str(project.id)
    watch_stock_data["user_id"] = str(user.id)
    stock = await crud.create_watch_stock(watch_stock_data)

    # Get price information for the newly created stock
    price_info = get_price_snapshot(stock.symbol)
    public_stock = WatchStockPublic(**stock.model_dump())
    public_stock.price = price_info.get("price", 0.0)
    public_stock.change = price_info.get("day_change_percent", 0.0)

    return public_stock


@stock_router.delete("/{stock_id}", response_model=None)
async def delete_watch_stock(*, stock: AuthorizedWatchStockDep):
    await crud.delete_watch_stock(str(stock.id))
    return None
