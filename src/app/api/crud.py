"""
CRUD operations for MongoDB collections
"""

import secrets
import time
from typing import List, Literal, Optional, overload

from bson import ObjectId

from app.models.base import Pager, Sorter
from app.models.models import MemberRole
from app.models.store import (AgentStore, AnalysisTaskStore, AnalysisTaskExecutionStore, DataSourceStore,
                              FavorTickerStore, PortfolioStore,
                              ProjectInviteStore, ProjectMemberStore,
                              ProjectStore, ProviderConfigStore, UserStore,
                              WatchStockStore)


# User CRUD operations
async def create_user(user_data: dict) -> UserStore:
    """Create a new user"""
    return await UserStore.create(user_data)


async def get_users(filter={}, pager: Optional[Pager] = None) -> List[UserStore]:
    """Get users with optional filter"""
    return await UserStore.get_all(filter, pager=pager)


@overload
async def get_user_by_id(
    user_id: str, raise_on_empty: Literal[False]
) -> Optional[UserStore]: ...


@overload
async def get_user_by_id(
    user_id: str, raise_on_empty: Literal[True] = True
) -> UserStore: ...


async def get_user_by_id(
    user_id: str, raise_on_empty: bool = True
) -> Optional[UserStore]:
    """Get user by ID"""
    user = await UserStore.get_by_id(user_id)
    if raise_on_empty and not user:
        from fastapi import HTTPException

        raise HTTPException(status_code=404, detail=f"User {user_id} not found")
    return user


async def update_user_by_id(user_id: str, update_data: dict) -> Optional[UserStore]:
    """Update user by ID"""
    await UserStore.update_one({"_id": ObjectId(user_id)}, update_data)
    return await UserStore.get_by_id(user_id)


# Project CRUD operations
async def create_project(project_data: dict) -> ProjectStore:
    """Create a new project"""
    return await ProjectStore.create(project_data)


async def get_projects_by_user_id(
    user_id: str, pager: Optional[Pager] = None
) -> List[ProjectStore]:
    """Get projects by user ID"""
    memberships = await ProjectMemberStore.get_all({"user_id": user_id})
    project_ids = [m.project_id for m in memberships]
    if not project_ids:
        return []
    project_object_ids = [ObjectId(pid) for pid in project_ids]
    return await ProjectStore.get_all({"_id": {"$in": project_object_ids}}, pager=pager)


@overload
async def get_project_by_id(
    project_id: str, raise_on_empty: Literal[False]
) -> Optional[ProjectStore]: ...


@overload
async def get_project_by_id(
    project_id: str, raise_on_empty: Literal[True] = True
) -> ProjectStore: ...


async def get_project_by_id(
    project_id: str, raise_on_empty: bool = True
) -> Optional[ProjectStore]:
    """Get project by ID"""
    project = await ProjectStore.get_by_id(project_id)
    if raise_on_empty and not project:
        from fastapi import HTTPException

        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")
    return project


async def update_project(project_id: str, update_data: dict) -> bool:
    """Update project"""
    return await ProjectStore.update_one({"_id": ObjectId(project_id)}, update_data)


async def delete_project(project_id: str) -> int:
    """Delete project"""
    return await ProjectStore.delete({"_id": ObjectId(project_id)})


# Project Member CRUD operations
async def create_project_member(member_data: dict) -> ProjectMemberStore:
    """Create a new project member"""
    return await ProjectMemberStore.create(member_data)


async def get_project_members(project_id: str) -> List[ProjectMemberStore]:
    """Get project members with optional filter"""
    return await ProjectMemberStore.get_all({"project_id": project_id})


async def get_project_membership(
    project_id: str, user_id: str
) -> Optional[ProjectMemberStore]:
    """Get project membership for a user"""
    return await ProjectMemberStore.get_one(
        {"project_id": project_id, "user_id": user_id}
    )


async def check_user_is_admin(project_id: str, user_id: str) -> bool:
    """Check if user is admin of the project"""
    membership = await ProjectMemberStore.get_one(
        {"project_id": project_id, "user_id": user_id}
    )
    return membership and membership.role == MemberRole.admin


async def check_user_is_member(project_id: str, user_id: str) -> bool:
    """Check if user is member of the project"""
    membership = await ProjectMemberStore.get_one(
        {"project_id": project_id, "user_id": user_id}
    )
    return membership is not None


async def update_project_member_role(project_id: str, user_id: str, role: str) -> bool:
    """Update project member role"""
    return await ProjectMemberStore.update_one(
        {"project_id": project_id, "user_id": user_id}, {"role": role}
    )


async def delete_project_member(project_id: str, user_id: str) -> int:
    """Delete project member"""
    return await ProjectMemberStore.delete(
        {"project_id": project_id, "user_id": user_id}
    )


async def delete_project_members(project_id: str) -> int:
    """Delete all members of a project"""
    return await ProjectMemberStore.delete({"project_id": project_id})


# Project Invite CRUD operations
async def create_project_invite(project_id: str, role: str) -> ProjectInviteStore:
    """Create a new project invite"""
    # Generate a secure token
    token = secrets.token_urlsafe(32)
    expires_at = int(time.time()) + (24 * 60 * 60)
    invite_data = {
        "project_id": project_id,
        "role": role,
        "token": token,
        "expires_at": expires_at,
    }
    return await ProjectInviteStore.create(invite_data)


async def get_project_invite_by_token(token: str) -> Optional[ProjectInviteStore]:
    """Get project invite by token"""
    return await ProjectInviteStore.get_one({"token": token})


async def delete_project_invite(token: str) -> int:
    """Delete project invite"""
    return await ProjectInviteStore.delete({"token": token})


async def cleanup_expired_invites() -> int:
    """Clean up expired invites"""
    import time

    current_time = int(time.time())
    return await ProjectInviteStore.delete({"expires_at": {"$lt": current_time}})


# Portfolio CRUD operations
async def create_portfolio(portfolio_data: dict) -> PortfolioStore:
    """Create a new portfolio"""
    return await PortfolioStore.create(portfolio_data)


async def get_portfolios(
    filter={}, pager: Optional[Pager] = None
) -> List[PortfolioStore]:
    """Get portfolios with optional filter"""
    return await PortfolioStore.get_all(filter, pager=pager)


@overload
async def get_portfolio_by_id(
    portfolio_id: str, raise_on_empty: Literal[False] = False
) -> Optional[PortfolioStore]: ...


@overload
async def get_portfolio_by_id(
    portfolio_id: str, raise_on_empty: Literal[True]
) -> PortfolioStore: ...


async def get_portfolio_by_id(
    portfolio_id: str, raise_on_empty: bool = False
) -> Optional[PortfolioStore]:
    """Get portfolio by ID"""
    portfolio = await PortfolioStore.get_by_id(portfolio_id)
    if raise_on_empty and not portfolio:
        from fastapi import HTTPException

        raise HTTPException(
            status_code=404, detail=f"Portfolio {portfolio_id} not found"
        )
    return portfolio


async def update_portfolio(portfolio_id: str, update_data: dict) -> bool:
    """Update portfolio"""
    return await PortfolioStore.update_one({"_id": ObjectId(portfolio_id)}, update_data)


async def delete_portfolio(portfolio_id: str) -> int:
    """Delete portfolio"""
    return await PortfolioStore.delete({"_id": ObjectId(portfolio_id)})


# Provider Config CRUD operations
async def create_provider_config(config_data: dict) -> ProviderConfigStore:
    """Create a new provider config"""
    return await ProviderConfigStore.create(config_data)


async def get_provider_configs(
    filter={}, pager: Optional[Pager] = None
) -> List[ProviderConfigStore]:
    """Get provider configs with optional filter"""
    return await ProviderConfigStore.get_all(filter, pager=pager)


@overload
async def get_provider_config_by_id(
    config_id: str, raise_on_empty: Literal[False]
) -> Optional[ProviderConfigStore]: ...


@overload
async def get_provider_config_by_id(
    config_id: str, raise_on_empty: Literal[True] = True
) -> ProviderConfigStore: ...


async def get_provider_config_by_id(
    config_id: str, raise_on_empty: bool = True
) -> Optional[ProviderConfigStore]:
    """Get provider config by ID"""
    config = await ProviderConfigStore.get_by_id(config_id)
    if raise_on_empty and not config:
        from fastapi import HTTPException

        raise HTTPException(
            status_code=404, detail=f"Provider config {config_id} not found"
        )
    return config


async def update_provider_config(config_id: str, update_data: dict) -> bool:
    """Update provider config"""
    return await ProviderConfigStore.update_one(
        {"_id": ObjectId(config_id)}, update_data
    )


async def delete_provider_config(config_id: str) -> int:
    """Delete provider config"""
    return await ProviderConfigStore.delete({"_id": ObjectId(config_id)})


# Watch Stock CRUD operations
async def create_watch_stock(stock_data: dict) -> WatchStockStore:
    """Create a new watch stock"""
    return await WatchStockStore.create(stock_data)


async def get_watch_stocks(
    filter={}, pager: Optional[Pager] = None
) -> List[WatchStockStore]:
    """Get watch stocks with optional filter"""
    return await WatchStockStore.get_all(filter, pager=pager)


@overload
async def get_watch_stock_by_id(
    stock_id: str, raise_on_empty: Literal[False]
) -> Optional[WatchStockStore]: ...


@overload
async def get_watch_stock_by_id(
    stock_id: str, raise_on_empty: Literal[True] = True
) -> WatchStockStore: ...


async def get_watch_stock_by_id(
    stock_id: str, raise_on_empty: bool = True
) -> Optional[WatchStockStore]:
    """Get watch stock by ID"""
    stock = await WatchStockStore.get_by_id(stock_id)
    if raise_on_empty and not stock:
        from fastapi import HTTPException

        raise HTTPException(status_code=404, detail=f"Watch stock {stock_id} not found")
    return stock


async def delete_watch_stock(stock_id: str) -> int:
    """Delete watch stock"""
    return await WatchStockStore.delete({"_id": ObjectId(stock_id)})


# Analysis Task CRUD operations
async def create_analysis_task(task_data: dict) -> AnalysisTaskStore:
    """Create a new analysis task"""
    return await AnalysisTaskStore.create(task_data)


async def get_analysis_tasks(
    filter={}, pager: Optional[Pager] = None
) -> List[AnalysisTaskStore]:
    """Get analysis tasks with optional filter"""
    return await AnalysisTaskStore.get_all(filter, pager=pager)


@overload
async def get_analysis_task_by_id(
    task_id: str, raise_on_empty: Literal[False]
) -> Optional[AnalysisTaskStore]: ...


@overload
async def get_analysis_task_by_id(
    task_id: str, raise_on_empty: Literal[True] = True
) -> AnalysisTaskStore: ...


async def get_analysis_task_by_id(
    task_id: str, raise_on_empty: bool = True
) -> Optional[AnalysisTaskStore]:
    """Get analysis task by ID"""
    task = await AnalysisTaskStore.get_by_id(task_id)
    if raise_on_empty and not task:
        from fastapi import HTTPException

        raise HTTPException(
            status_code=404, detail=f"Analysis task {task_id} not found"
        )
    return task


async def update_analysis_task(task_id: str, update_data: dict) -> bool:
    """Update analysis task"""
    return await AnalysisTaskStore.update_one({"_id": ObjectId(task_id)}, update_data)


async def cancel_analysis_task(task_id: str) -> bool:
    """Cancel an analysis task"""
    import time

    update_data = {"status": "cancelled", "updated_at": int(time.time())}
    return await AnalysisTaskStore.update_one({"_id": ObjectId(task_id)}, update_data)


async def delete_analysis_task(task_id: str) -> int:
    """Delete an analysis task"""
    return await AnalysisTaskStore.delete({"_id": ObjectId(task_id)})


# Analysis Task Execution CRUD operations
async def create_analysis_task_execution(execution_data: dict) -> AnalysisTaskExecutionStore:
    """Create a new analysis task execution"""
    return await AnalysisTaskExecutionStore.create(execution_data)


async def get_analysis_task_executions(
    filter={}, pager: Optional[Pager] = None, sorter: Optional[Sorter] = None
) -> List[AnalysisTaskExecutionStore]:
    """Get analysis task executions with optional filter"""
    return await AnalysisTaskExecutionStore.get_all(filter, pager=pager, sorter=sorter)


@overload
async def get_analysis_task_execution_by_id(
    execution_id: str, raise_on_empty: Literal[False]
) -> Optional[AnalysisTaskExecutionStore]: ...


@overload
async def get_analysis_task_execution_by_id(
    execution_id: str, raise_on_empty: Literal[True] = True
) -> AnalysisTaskExecutionStore: ...


async def get_analysis_task_execution_by_id(
    execution_id: str, raise_on_empty: bool = True
) -> Optional[AnalysisTaskExecutionStore]:
    """Get analysis task execution by ID"""
    execution = await AnalysisTaskExecutionStore.get_by_id(execution_id)
    if raise_on_empty and not execution:
        from fastapi import HTTPException

        raise HTTPException(
            status_code=404, detail=f"Analysis task execution {execution_id} not found"
        )
    return execution


async def update_analysis_task_execution(execution_id: str, update_data: dict) -> bool:
    """Update analysis task execution"""
    return await AnalysisTaskExecutionStore.update_one(
        {"_id": ObjectId(execution_id)}, update_data
    )


async def delete_analysis_task_execution(execution_id: str) -> int:
    """Delete analysis task execution"""
    return await AnalysisTaskExecutionStore.delete({"_id": ObjectId(execution_id)})


# Favor Ticker CRUD operations
async def create_favor_ticker(ticker_data: dict) -> FavorTickerStore:
    """Create a new favor ticker"""
    return await FavorTickerStore.create(ticker_data)


async def get_favor_tickers(
    filter={}, pager: Optional[Pager] = None
) -> List[FavorTickerStore]:
    """Get favor tickers with optional filter"""
    return await FavorTickerStore.get_all(filter, pager=pager)


@overload
async def get_favor_ticker_by_id(
    ticker_id: str, raise_on_empty: Literal[False]
) -> Optional[FavorTickerStore]: ...


@overload
async def get_favor_ticker_by_id(
    ticker_id: str, raise_on_empty: Literal[True] = True
) -> FavorTickerStore: ...


async def get_favor_ticker_by_id(
    ticker_id: str, raise_on_empty: bool = True
) -> Optional[FavorTickerStore]:
    """Get favor ticker by ID"""
    ticker = await FavorTickerStore.get_by_id(ticker_id)
    if raise_on_empty and not ticker:
        from fastapi import HTTPException

        raise HTTPException(
            status_code=404, detail=f"Favor ticker {ticker_id} not found"
        )
    return ticker


async def update_favor_ticker(ticker_id: str, update_data: dict) -> bool:
    """Update favor ticker"""
    return await FavorTickerStore.update_one({"_id": ObjectId(ticker_id)}, update_data)


async def delete_favor_ticker(ticker_id: str) -> int:
    """Delete favor ticker"""
    return await FavorTickerStore.delete({"_id": ObjectId(ticker_id)})


# Agent CRUD operations
async def create_agent(agent_data: dict) -> AgentStore:
    """Create a new agent"""
    return await AgentStore.create(agent_data)


async def get_agents(filter={}, pager: Optional[Pager] = None) -> List[AgentStore]:
    """Get agents with optional project filter"""
    return await AgentStore.get_all(filter, pager=pager)


@overload
async def get_agent_by_id(
    agent_id: str, raise_on_empty: Literal[False]
) -> Optional[AgentStore]: ...


@overload
async def get_agent_by_id(
    agent_id: str, raise_on_empty: Literal[True] = True
) -> AgentStore: ...


async def get_agent_by_id(
    agent_id: str, raise_on_empty: bool = True
) -> Optional[AgentStore]:
    """Get agent by ID"""
    agent = await AgentStore.get_by_id(agent_id)
    if raise_on_empty and not agent:
        from fastapi import HTTPException

        raise HTTPException(status_code=404, detail=f"Agent {agent_id} not found")
    return agent


async def update_agent(agent_id: str, update_data: dict) -> bool:
    """Update agent"""
    return await AgentStore.update_one({"_id": ObjectId(agent_id)}, update_data)


async def delete_agent(agent_id: str) -> int:
    """Delete agent"""
    return await AgentStore.delete({"_id": ObjectId(agent_id)})


# DataSource CRUD operations
async def create_data_source(data: dict) -> DataSourceStore:
    return await DataSourceStore.create(data)


async def get_data_sources(
    filter={}, pager: Optional[Pager] = None
) -> List[DataSourceStore]:
    return await DataSourceStore.get_all(filter, pager=pager)


@overload
async def get_data_source_by_id(
    data_source_id: str, raise_on_empty: Literal[False]
) -> Optional[DataSourceStore]: ...


@overload
async def get_data_source_by_id(
    data_source_id: str, raise_on_empty: Literal[True] = True
) -> DataSourceStore: ...


async def get_data_source_by_id(
    data_source_id: str, raise_on_empty: bool = True
) -> Optional[DataSourceStore]:
    """Get data source by ID"""
    data_source = await DataSourceStore.get_by_id(data_source_id)
    if raise_on_empty and not data_source:
        from fastapi import HTTPException

        raise HTTPException(
            status_code=404, detail=f"Data source {data_source_id} not found"
        )
    return data_source


async def update_data_source(data_source_id: str, update_data: dict) -> bool:
    return await DataSourceStore.update_one(
        {"_id": ObjectId(data_source_id)}, update_data
    )


async def delete_data_source(data_source_id: str) -> int:
    return await DataSourceStore.delete({"_id": ObjectId(data_source_id)})
