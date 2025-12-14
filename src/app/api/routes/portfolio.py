from typing import List, Optional

from fastapi import APIRouter, HTTPException, Query

import app.api.crud as crud
from app.api.deps import AuthorizedPortfolioDep, AuthorizedProjectDep, UserDep
from app.api.schemes import PortfolioCreate, PortfolioPublic, PortfolioUpdate

portfolio_router = APIRouter(
    prefix="/projects/{project_id}/portfolios", tags=["portfolio"]
)


@portfolio_router.get("", response_model=List[PortfolioPublic])
async def list_project_portfolios(
    *,
    user: UserDep,
    project: AuthorizedProjectDep,
):
    """List all portfolios for a specific project"""
    portfolios = await crud.get_portfolios(filter={"project_id": str(project.id)})
    return [PortfolioPublic(**portfolio.model_dump()) for portfolio in portfolios]


@portfolio_router.get("/{portfolio_id}", response_model=PortfolioPublic)
async def get_project_portfolio(*, portfolio: AuthorizedPortfolioDep):
    """Get a specific portfolio within a project"""
    return PortfolioPublic(**portfolio.model_dump())


@portfolio_router.post("", response_model=PortfolioPublic)
async def create_project_portfolio(
    *, user: UserDep, project: AuthorizedProjectDep, portfolio: PortfolioCreate
):
    """Create a new portfolio for a project"""
    portfolio_dict = portfolio.model_dump()
    portfolio_dict["project_id"] = str(project.id)
    portfolio_dict["user_id"] = str(user.id)

    portfolio_model = await crud.create_portfolio(portfolio_dict)
    return PortfolioPublic(**portfolio_model.model_dump())


@portfolio_router.put("/{portfolio_id}", response_model=PortfolioPublic)
async def update_project_portfolio(
    *, portfolio: AuthorizedPortfolioDep, portfolio_update: PortfolioUpdate
):
    """Update an existing portfolio within a project"""
    portfolio_data = portfolio_update.model_dump(exclude_unset=True)
    await crud.update_portfolio(str(portfolio.id), portfolio_data)
    updated = await crud.get_portfolio_by_id(str(portfolio.id))
    return PortfolioPublic(**updated.model_dump())


@portfolio_router.delete("/{portfolio_id}")
async def delete_project_portfolio(*, portfolio: AuthorizedPortfolioDep):
    """Delete a portfolio from a project"""
    await crud.delete_portfolio(str(portfolio.id))
    return {"message": "Portfolio deleted successfully"}
