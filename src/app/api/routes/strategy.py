from typing import List, Optional
from bson import ObjectId
from fastapi import APIRouter, HTTPException, Query

from app.api.deps import UserDep
from app.api.crud import (
    get_project_by_id,
    check_user_is_member,
)
from app.api.schemes import StrategyPublic, StrategyCreate, StrategyUpdate
from app.models.store import StrategyStore

strategy_router = APIRouter(prefix="/projects", tags=["strategy"])

@strategy_router.get("/{project_id}/strategies", response_model=List[StrategyPublic])
async def list_strategies(
    *, 
    user: UserDep, 
    project_id: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100)
):
    """List all strategies for a specific project"""
    project = await get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    is_member = await check_user_is_member(project_id, str(user.id))
    if not is_member:
        raise HTTPException(status_code=403, detail="Access denied")
    
    strategies = await StrategyStore.get_all({"project_id": project_id})
    return [StrategyPublic(**strategy.model_dump()) for strategy in strategies]

@strategy_router.get("/{project_id}/strategies/{strategy_id}", response_model=StrategyPublic)
async def get_strategy(
    *, 
    user: UserDep, 
    project_id: str, 
    strategy_id: str
):
    """Get a specific strategy for a project"""
    project = await get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    is_member = await check_user_is_member(project_id, str(user.id))
    if not is_member:
        raise HTTPException(status_code=403, detail="Access denied")
    
    strategy = await StrategyStore.get_by_id(strategy_id)
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    
    if strategy.project_id != project_id:
        raise HTTPException(status_code=404, detail="Strategy not found in this project")
    
    return StrategyPublic(**strategy.model_dump())

@strategy_router.post("/{project_id}/strategies", response_model=StrategyPublic)
async def create_strategy(
    *, 
    user: UserDep, 
    project_id: str, 
    strategy: StrategyCreate
):
    """Create a new strategy for a project"""
    project = await get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    is_member = await check_user_is_member(project_id, str(user.id))
    if not is_member:
        raise HTTPException(status_code=403, detail="Access denied")
    
    strategy_dict = strategy.model_dump()
    strategy_dict["project_id"] = project_id
    strategy_dict["user_id"] = str(user.id)
    
    strategy_model = await StrategyStore.create(strategy_dict)
    return StrategyPublic(**strategy_model.model_dump())

@strategy_router.put("/{project_id}/strategies/{strategy_id}", response_model=StrategyPublic)
async def update_strategy(
    *, 
    user: UserDep, 
    project_id: str, 
    strategy_id: str, 
    strategy: StrategyUpdate
):
    """Update an existing strategy"""
    project = await get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    is_member = await check_user_is_member(project_id, str(user.id))
    if not is_member:
        raise HTTPException(status_code=403, detail="Access denied")
    
    existing_strategy = await StrategyStore.get_by_id(strategy_id)
    if not existing_strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    
    if existing_strategy.project_id != project_id:
        raise HTTPException(status_code=404, detail="Strategy not found in this project")
    
    strategy_data = strategy.model_dump(exclude_unset=True)
    await StrategyStore.update_one({"_id": ObjectId(strategy_id)}, strategy_data)
    updated = await StrategyStore.get_by_id(strategy_id)
    return StrategyPublic(**updated.model_dump())

@strategy_router.delete("/{project_id}/strategies/{strategy_id}")
async def delete_strategy(
    *, 
    user: UserDep, 
    project_id: str, 
    strategy_id: str
):
    """Delete a strategy from a project"""
    project = await get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    is_member = await check_user_is_member(project_id, str(user.id))
    if not is_member:
        raise HTTPException(status_code=403, detail="Access denied")
    
    strategy = await StrategyStore.get_by_id(strategy_id)
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    
    if strategy.project_id != project_id:
        raise HTTPException(status_code=404, detail="Strategy not found in this project")
    
    await StrategyStore.delete({"_id": ObjectId(strategy_id)})
    return {"message": "Strategy deleted successfully"}

@strategy_router.post("/{project_id}/strategies/{strategy_id}/run")
async def run_strategy(
    *, 
    user: UserDep, 
    project_id: str, 
    strategy_id: str
):
    """Run a strategy for a project"""
    project = await get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    is_member = await check_user_is_member(project_id, str(user.id))
    if not is_member:
        raise HTTPException(status_code=403, detail="Access denied")
    
    strategy = await StrategyStore.get_by_id(strategy_id)
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    
    if strategy.project_id != project_id:
        raise HTTPException(status_code=404, detail="Strategy not found in this project")
    
    # TODO: Implement actual strategy execution logic
    # For now, return a placeholder response
    return {"message": "Strategy execution started", "strategy_id": strategy_id, "status": "pending"}

@strategy_router.get("/{project_id}/strategies/{strategy_id}/results")
async def get_strategy_results(
    *, 
    user: UserDep, 
    project_id: str, 
    strategy_id: str,
    limit: int = Query(50, ge=1, le=100)
):
    """Get strategy execution results"""
    project = await get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    is_member = await check_user_is_member(project_id, str(user.id))
    if not is_member:
        raise HTTPException(status_code=403, detail="Access denied")
    
    strategy = await StrategyStore.get_by_id(strategy_id)
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    
    if strategy.project_id != project_id:
        raise HTTPException(status_code=404, detail="Strategy not found in this project")
    
    # TODO: Implement actual strategy results retrieval
    # For now, return placeholder results
    return {
        "strategy_id": strategy_id,
        "project_id": project_id,
        "results": [],
        "last_run": None,
        "metrics": {}
    }