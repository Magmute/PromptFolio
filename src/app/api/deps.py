from typing import Annotated

from bson import ObjectId
from fastapi import Depends, HTTPException, status

from app.api import crud
from app.models.base import Pager
from app.models.store import (AgentStore, AnalysisTaskStore, AnalysisTaskExecutionStore, DataSourceStore,
                              PortfolioStore, ProjectStore, UserStore,
                              WatchStockStore)
from app.utils.logger import MongoLogger


async def pager_parameters(page: int = 1, page_size: int = 100) -> Pager:
    return Pager(page=page, page_size=page_size)


PagerDep = Annotated[Pager, Depends(pager_parameters)]


async def get_current_user() -> UserStore:
    # eg: set _id is "507f1f77bcf86cd799439011" for demonstration purposes
    try:
        user_id = "507f1f77bcf86cd799439011"
        user = await crud.get_user_by_id(user_id, raise_on_empty=True)
        MongoLogger.set_current_user_id(str(user.id))

        return user
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found or unauthorized",
        )


UserDep = Annotated[UserStore, Depends(get_current_user)]


async def get_authorized_project(user: UserDep, project_id: str) -> ProjectStore:
    project = await crud.get_project_by_id(project_id, raise_on_empty=True)

    is_member = await crud.check_user_is_member(project_id, str(user.id))
    if not is_member:
        is_admin = await crud.check_user_is_admin(project_id, str(user.id))
        if not is_admin:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, detail="Access denied"
            )

    return project


AuthorizedProjectDep = Annotated[ProjectStore, Depends(get_authorized_project)]


async def get_authorized_agent(
    project: AuthorizedProjectDep, agent_id: str
) -> AgentStore:
    agent = await crud.get_agent_by_id(agent_id, raise_on_empty=True)
    if agent.project_id != str(project.id):
        raise HTTPException(
            status_code=404, detail=f"Agent not found in project {project.id}"
        )

    return agent


AuthorizedAgentDep = Annotated[AgentStore, Depends(get_authorized_agent)]


async def get_authorized_data_source(
    project: AuthorizedProjectDep, data_source_id: str
) -> DataSourceStore:
    data_source = await crud.get_data_source_by_id(data_source_id, raise_on_empty=True)
    if data_source.project_id != str(project.id):
        raise HTTPException(
            status_code=404, detail=f"DataSource not found in project {project.id}"
        )

    return data_source


AuthorizedDataSourceDep = Annotated[
    DataSourceStore, Depends(get_authorized_data_source)
]


async def get_authorized_portfolio(
    project: AuthorizedProjectDep, portfolio_id: str
) -> PortfolioStore:
    portfolio = await crud.get_portfolio_by_id(portfolio_id, raise_on_empty=True)
    if portfolio.project_id != str(project.id):
        raise HTTPException(
            status_code=404, detail=f"Portfolio not found in project {project.id}"
        )

    return portfolio


AuthorizedPortfolioDep = Annotated[PortfolioStore, Depends(get_authorized_portfolio)]


async def get_authorized_watch_stock(
    project: AuthorizedProjectDep, stock_id: str
) -> WatchStockStore:
    stock = await crud.get_watch_stock_by_id(stock_id, raise_on_empty=True)
    if stock.project_id != str(project.id):
        raise HTTPException(
            status_code=404, detail=f"WatchStock not found in project {project.id}"
        )

    return stock


AuthorizedWatchStockDep = Annotated[
    WatchStockStore, Depends(get_authorized_watch_stock)
]


async def get_authorized_ayalysis_task(
    project: AuthorizedProjectDep, task_id: str
) -> AnalysisTaskStore:
    task = await crud.get_analysis_task_by_id(task_id, raise_on_empty=True)
    if task.project_id != str(project.id):
        raise HTTPException(
            status_code=404, detail=f"AnalysisTask not found in project {project.id}"
        )

    return task


AuthorizedAnalysisTaskDep = Annotated[
    AnalysisTaskStore, Depends(get_authorized_ayalysis_task)
]


async def get_authorized_analysis_task_execution(
    project: AuthorizedProjectDep, execution_id: str
) -> AnalysisTaskExecutionStore:
    execution = await crud.get_analysis_task_execution_by_id(execution_id, raise_on_empty=True)
    if execution.project_id != str(project.id):
        raise HTTPException(
            status_code=404, detail=f"AnalysisTaskExecution not found in project {project.id}"
        )

    return execution


AuthorizedAnalysisTaskExecutionDep = Annotated[
    AnalysisTaskExecutionStore, Depends(get_authorized_analysis_task_execution)
]
