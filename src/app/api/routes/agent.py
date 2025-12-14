from typing import List

from fastapi import APIRouter, Body, Depends, HTTPException

import app.api.crud as crud
from app.api.deps import AuthorizedAgentDep, AuthorizedProjectDep, PagerDep, UserDep
from app.api.schemes import AgentCreate, AgentPublic, AgentUpdate

agent_router = APIRouter(prefix="/projects/{project_id}/agents", tags=["agents"])


@agent_router.post("", response_model=AgentPublic)
async def create_agent(
    agent_in: AgentCreate,
    project: AuthorizedProjectDep,
):
    agent_dict = agent_in.model_dump()
    agent_dict["project_id"] = str(project.id)
    agent = await crud.create_agent(agent_dict)
    return AgentPublic.model_validate(agent.model_dump())


@agent_router.get("", response_model=List[AgentPublic])
async def list_agents(
    project: AuthorizedProjectDep,
    pager: PagerDep,
):
    filter = {"project_id": str(project.id)}
    agents = await crud.get_agents(filter, pager=pager)
    return [AgentPublic.model_validate(agent.model_dump()) for agent in agents]


@agent_router.get("/{agent_id}", response_model=AgentPublic)
async def get_agent(
    agent: AuthorizedAgentDep,
):
    return AgentPublic.model_validate(agent.model_dump())


@agent_router.put("/{agent_id}", response_model=AgentPublic)
async def update_agent(
    agent_in: AgentUpdate,
    agent: AuthorizedAgentDep,
):
    update_data = agent_in.model_dump(exclude_unset=True)
    await crud.update_agent(str(agent.id), update_data)
    updated_agent = await crud.get_agent_by_id(str(agent.id))
    return AgentPublic.model_validate(updated_agent.model_dump())


@agent_router.delete("/{agent_id}")
async def delete_agent(
    agent: AuthorizedAgentDep,
):
    await crud.delete_agent(str(agent.id))
