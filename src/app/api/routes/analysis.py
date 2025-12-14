import json
import time
import traceback
from typing import List, Optional

import httpx
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query
from typing_extensions import Annotated, Literal, overload

import app.api.crud as crud
from app.api.deps import (AuthorizedAnalysisTaskDep,
                          AuthorizedAnalysisTaskExecutionDep,
                          AuthorizedProjectDep, PagerDep, UserDep)
from app.api.schemes import (AnalysisTaskCreate, AnalysisTaskExecutionCreate,
                             AnalysisTaskExecutionPublic,
                             AnalysisTaskExecutionUpdate, AnalysisTaskPublic,
                             AnalysisTaskUpdate)
from app.core.claude_analysis import execute_analysis_task_with_claude
from app.models.models import AnalysisTaskExecutionStatus

# Analysis Task endpoints
analysis_router = APIRouter(
    prefix="/projects/{project_id}/analysis-tasks", tags=["analysis-tasks"]
)


@analysis_router.post("", response_model=AnalysisTaskPublic)
async def create_analysis_task(
    task_in: AnalysisTaskCreate,
    project: AuthorizedProjectDep,
):
    task_dict = task_in.model_dump()
    task_dict["project_id"] = str(project.id)
    task = await crud.create_analysis_task(task_dict)
    return AnalysisTaskPublic.model_validate(task.model_dump())


@analysis_router.get("", response_model=List[AnalysisTaskPublic])
async def list_analysis_tasks(
    project: AuthorizedProjectDep,
    pager: PagerDep,
):
    filter = {"project_id": str(project.id)}
    tasks = await crud.get_analysis_tasks(filter, pager=pager)
    return [AnalysisTaskPublic.model_validate(task.model_dump()) for task in tasks]


@analysis_router.get("/{task_id}", response_model=AnalysisTaskPublic)
async def get_analysis_task(
    task: AuthorizedAnalysisTaskDep,
):
    return AnalysisTaskPublic.model_validate(task.model_dump())


@analysis_router.put("/{task_id}", response_model=AnalysisTaskPublic)
async def update_analysis_task(
    task_in: AnalysisTaskUpdate,
    task: AuthorizedAnalysisTaskDep,
):
    update_data = task_in.model_dump(exclude_unset=True)
    if update_data:
        update_data["updated_at"] = int(time.time())
        await crud.update_analysis_task(str(task.id), update_data)

    updated_task = await crud.get_analysis_task_by_id(str(task.id), raise_on_empty=True)
    return AnalysisTaskPublic.model_validate(updated_task.model_dump())


@analysis_router.delete("/{task_id}")
async def delete_analysis_task(
    task: AuthorizedAnalysisTaskDep,
):
    deleted_count = await crud.delete_analysis_task(str(task.id))
    if deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Analysis task not found or already deleted",
        )

    return {"message": "Analysis task deleted successfully"}


async def cancel_analysis_task(
    task: AuthorizedAnalysisTaskDep,
):
    """Cancel an analysis task"""
    from fastapi import HTTPException

    # Check if task can be cancelled
    if task.status in ["completed", "cancelled", "failed"]:
        raise HTTPException(
            status_code=400, detail=f"Cannot cancel task in {task.status} status"
        )

    # Cancel the task
    success = await crud.cancel_analysis_task(str(task.id))
    if not success:
        raise HTTPException(status_code=500, detail="Failed to cancel analysis task")

    # Return updated task
    updated_task = await crud.get_analysis_task_by_id(str(task.id), raise_on_empty=True)
    return AnalysisTaskPublic.model_validate(updated_task.model_dump())


@analysis_router.post("/{task_id}/execute", response_model=AnalysisTaskExecutionPublic)
async def trigger_analysis_task_execution(
    task: AuthorizedAnalysisTaskDep,
    execution_in: AnalysisTaskExecutionCreate,
    background_tasks: BackgroundTasks,
):
    """Trigger a new execution for an analysis task"""
    from fastapi import HTTPException

    # Check if task is active
    if task.status != "active":
        raise HTTPException(
            status_code=400, detail=f"Cannot execute task with status {task.status}"
        )

    # Get portfolio snapshot if portfolio_id is provided
    portfolio_snapshot = {}
    if task.portfolio_id:
        portfolio = await crud.get_portfolio_by_id(
            task.portfolio_id, raise_on_empty=False
        )
        if portfolio:
            # Convert PortfolioPosition objects to dictionaries
            positions_data = []
            if portfolio.positions:
                for position in portfolio.positions:
                    positions_data.append(position.model_dump())

            portfolio_snapshot = {
                "id": str(portfolio.id),
                "name": portfolio.name,
                "cash": portfolio.cash,
                "positions": positions_data,
                "margin_requirement": portfolio.margin_requirement,
            }

    # Create execution data from task configuration
    execution_data = {
        "task_id": str(task.id),
        "tickers": execution_in.tickers or task.tickers,
        "portfolio_id": execution_in.portfolio_id or task.portfolio_id,
        "portfolio": portfolio_snapshot,
        "provider_id": execution_in.provider_id or task.provider_id,
        "model_name": execution_in.model_name or task.model_name,
        "prompt": execution_in.prompt or task.prompt,
        "agent_ids": execution_in.agent_ids or task.agent_ids,
        "data_source_ids": execution_in.data_source_ids,  # Use the provided data source IDs
        "project_id": str(task.project_id),
        "status": "pending",
        "context": {},
        "decision": {},
        "created_at": int(time.time()),
        "updated_at": int(time.time()),
    }

    # Handle prompt: if empty and agent_ids are provided, fetch prompts from agents
    prompt = execution_data.get("prompt", "")
    agent_ids = execution_data.get("agent_ids", [])

    if not prompt and agent_ids:
        agent_prompts = []
        for agent_id in agent_ids:
            try:
                agent = await crud.get_agent_by_id(agent_id, raise_on_empty=False)
                if agent and agent.prompt:
                    agent_prompts.append(f"## Agent: {agent.name}\n{agent.prompt}")
                    print(
                        f"[trigger_analysis_task_execution] Retrieved prompt for agent: {agent.name}"
                    )
            except Exception as e:
                print(
                    f"[trigger_analysis_task_execution] Error fetching agent {agent_id}: {e}"
                )

        if agent_prompts:
            prompt = "\n\n".join(agent_prompts)
            execution_data["prompt"] = prompt
            print(
                f"[trigger_analysis_task_execution] Combined prompts from {len(agent_prompts)} agents"
            )
        else:
            # Fallback default prompt if no agent prompts found
            prompt = "Please analyze the provided financial data and generate investment recommendations."
            execution_data["prompt"] = prompt
            print(f"[trigger_analysis_task_execution] Using default prompt as fallback")

    execution = await crud.create_analysis_task_execution(execution_data)

    # Add background task to execute the analysis using Claude Code SDK
    background_tasks.add_task(execute_analysis_task_with_claude, str(execution.id))

    return AnalysisTaskExecutionPublic.model_validate(execution.model_dump())


# Analysis Task Execution endpoints
execution_router = APIRouter(
    prefix="/projects/{project_id}/analysis-task-executions",
    tags=["analysis-executions"],
)


# analysis entry point
@execution_router.post("", response_model=AnalysisTaskExecutionPublic)
async def create_analysis_task_execution(
    execution_in: AnalysisTaskExecutionCreate,
    project: AuthorizedProjectDep,
    background_tasks: BackgroundTasks,
):
    execution_data = execution_in.model_dump()
    execution_data["project_id"] = str(project.id)
    execution_data["status"] = AnalysisTaskExecutionStatus.pending
    execution_data["created_at"] = int(time.time())
    execution_data["updated_at"] = int(time.time())

    execution = await crud.create_analysis_task_execution(execution_data)
    background_tasks.add_task(execute_analysis_task_with_claude, str(execution.id))

    return AnalysisTaskExecutionPublic.model_validate(execution.model_dump())


@execution_router.get("", response_model=List[AnalysisTaskExecutionPublic])
async def get_analysis_task_executions(
    project: AuthorizedProjectDep,
    pager: PagerDep,
    task_id: Optional[str] = None,
    agent_id: Optional[str] = None,
):
    """Get all analysis task executions for a project, optionally filtered by task_id or agent_id"""
    filter = {"project_id": str(project.id)}
    if task_id:
        filter["task_id"] = task_id
    if agent_id:
        filter["agent_ids"] = agent_id

    # Sort by created_at in descending order (most recent first)
    from app.models.base import Sorter

    sorter = Sorter(order_by="created_at", sort="desc")

    executions = await crud.get_analysis_task_executions(
        filter, pager=pager, sorter=sorter
    )
    return [
        AnalysisTaskExecutionPublic.model_validate(execution.model_dump())
        for execution in executions
    ]


@execution_router.get("/{execution_id}", response_model=AnalysisTaskExecutionPublic)
async def get_analysis_task_execution(
    execution: AuthorizedAnalysisTaskExecutionDep,
):
    """Get a specific analysis task execution"""
    return AnalysisTaskExecutionPublic.model_validate(execution.model_dump())


@execution_router.put("/{execution_id}", response_model=AnalysisTaskExecutionPublic)
async def update_analysis_task_execution(
    execution_in: AnalysisTaskExecutionUpdate,
    execution: AuthorizedAnalysisTaskExecutionDep,
):
    """Update an analysis task execution (typically status, context, or decision)"""
    update_data = execution_in.model_dump(exclude_unset=True)
    if update_data:
        update_data["updated_at"] = int(time.time())
        await crud.update_analysis_task_execution(str(execution.id), update_data)

    updated_execution = await crud.get_analysis_task_execution_by_id(
        str(execution.id), raise_on_empty=True
    )
    return AnalysisTaskExecutionPublic.model_validate(updated_execution.model_dump())


@execution_router.delete("/{execution_id}")
async def delete_analysis_task_execution(
    execution: AuthorizedAnalysisTaskExecutionDep,
):
    """Delete an analysis task execution"""
    deleted_count = await crud.delete_analysis_task_execution(str(execution.id))
    if deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Analysis task execution not found or already deleted",
        )

    return {"message": "Analysis task execution deleted successfully"}
