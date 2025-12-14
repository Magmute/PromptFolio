from typing import List

from fastapi import APIRouter

import app.api.crud as crud
from app.api.deps import (AuthorizedDataSourceDep, AuthorizedProjectDep,
                          PagerDep, UserDep)
from app.api.schemes import (DataSourceCreate, DataSourcePublic,
                             DataSourceUpdate)

router = APIRouter(prefix="/projects/{project_id}/data-sources", tags=["dataSources"])


@router.post("", response_model=DataSourcePublic)
async def create_data_source(
    data_source_in: DataSourceCreate,
    project: AuthorizedProjectDep,
):
    data = data_source_in.model_dump()
    data["project_id"] = str(project.id)
    data_source = await crud.create_data_source(data)
    return DataSourcePublic.model_validate(data_source.model_dump())


@router.get("", response_model=List[DataSourcePublic])
async def list_data_sources(
    project: AuthorizedProjectDep,
    pager: PagerDep,
):
    data_sources = await crud.get_data_sources(
        filter={"project_id": str(project.id)}, pager=pager
    )
    return [DataSourcePublic.model_validate(ds.model_dump()) for ds in data_sources]


@router.get("/{data_source_id}", response_model=DataSourcePublic)
async def get_data_source(
    data_source: AuthorizedDataSourceDep,
):
    return DataSourcePublic.model_validate(data_source.model_dump())


@router.put("/{data_source_id}", response_model=DataSourcePublic)
async def update_data_source(
    data_source_in: DataSourceUpdate,
    data_source: AuthorizedDataSourceDep,
):
    update_data = data_source_in.model_dump(exclude_unset=True)
    await crud.update_data_source(str(data_source.id), update_data)
    updated = await crud.get_data_source_by_id(str(data_source.id))
    return DataSourcePublic.model_validate(updated.model_dump())


@router.delete("/{data_source_id}")
async def delete_data_source(
    data_source: AuthorizedDataSourceDep,
):
    await crud.delete_data_source(str(data_source.id))
    return {"message": "DataSource deleted successfully"}
