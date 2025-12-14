from typing import List

from fastapi import APIRouter, HTTPException

import app.api.crud as crud
from app.api.deps import PagerDep, UserDep
from app.api.schemes import ProviderConfigPublic
from app.models.models import ProviderConfig

provider_config_router = APIRouter(prefix="/provider-configs", tags=["providerConfigs"])


@provider_config_router.post("", response_model=ProviderConfigPublic)
async def create_provider_config(provider_config_in: ProviderConfig, user: UserDep):
    data = provider_config_in.model_dump()
    data["created_by"] = str(user.id)
    provider_config = await crud.create_provider_config(data)
    return ProviderConfigPublic(**provider_config.model_dump())


@provider_config_router.get("", response_model=List[ProviderConfigPublic])
async def list_provider_configs(pager: PagerDep, user: UserDep):
    filter = {"created_by": str(user.id)}
    provider_configs = await crud.get_provider_configs(filter, pager=pager)
    return [ProviderConfigPublic(**config.model_dump()) for config in provider_configs]


@provider_config_router.get("/{config_id}", response_model=ProviderConfigPublic)
async def get_provider_config(config_id: str, user: UserDep):
    provider_config = await crud.get_provider_config_by_id(config_id)
    if not provider_config or provider_config.created_by != str(user.id):
        raise HTTPException(status_code=404, detail="Provider config not found")
    return ProviderConfigPublic(**provider_config.model_dump())


@provider_config_router.put("/{config_id}", response_model=ProviderConfigPublic)
async def update_provider_config_endpoint(
    config_id: str, provider_config_in: ProviderConfig, user: UserDep
):
    provider_config = await crud.get_provider_config_by_id(config_id)
    if not provider_config or provider_config.created_by != str(user.id):
        raise HTTPException(status_code=404, detail="Provider config not found")
    update_data = provider_config_in.model_dump(exclude_unset=True)
    await crud.update_provider_config(config_id, update_data)
    updated = await crud.get_provider_config_by_id(config_id)
    return ProviderConfigPublic(**updated.model_dump())


@provider_config_router.delete("/{config_id}")
async def delete_provider_config_endpoint(config_id: str, user: UserDep):
    provider_config = await crud.get_provider_config_by_id(config_id)
    if not provider_config or provider_config.created_by != str(user.id):
        raise HTTPException(status_code=404, detail="Provider config not found")
    await crud.delete_provider_config(config_id)
    return {"message": "Provider config deleted successfully"}
