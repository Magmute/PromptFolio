from typing import List

from fastapi import APIRouter, HTTPException

import app.api.crud as crud
from app.api.deps import PagerDep, UserDep
from app.api.schemes import (
    ProjectCreate,
    ProjectInviteCreate,
    ProjectInvitePublic,
    ProjectUpdate,
    ProjectWithMemberPublic,
    UserPublic,
)
from app.core.config import settings
from app.models.models import MemberRole

project_router = APIRouter(prefix="/projects", tags=["projects"])


async def get_project_with_members(project, user_id: str) -> ProjectWithMemberPublic:
    """Get project with enriched member information"""
    members = await crud.get_project_members(str(project.id))
    enriched_members = []
    for member in members:
        user = await crud.get_user_by_id(member.user_id)
        if user:
            enriched_member = {
                "user_id": member.user_id,
                "role": member.role,
                "user": UserPublic.model_validate(user.model_dump()),
                "project_id": str(project.id),
            }
            enriched_members.append(enriched_member)

    project_data = project.model_dump()
    project_data["members"] = enriched_members
    project_with_member_public = ProjectWithMemberPublic(**project_data)
    return project_with_member_public


@project_router.get("/members", response_model=List[UserPublic])
async def get_users(user: UserDep):
    users = await crud.get_users()
    return [UserPublic(**u.model_dump()) for u in users]


@project_router.post("", response_model=ProjectWithMemberPublic)
async def create_project(project_in: ProjectCreate, user: UserDep):
    project_dict = project_in.model_dump()
    project = await crud.create_project(project_dict)
    member_data = {
        "project_id": str(project.id),
        "user_id": str(user.id),
        "role": MemberRole.admin,
    }
    await crud.create_project_member(member_data)
    return await get_project_with_members(project, str(user.id))


@project_router.get("", response_model=List[ProjectWithMemberPublic])
async def list_project(pager: PagerDep, user: UserDep):
    projects = await crud.get_projects_by_user_id(str(user.id), pager=pager)
    result = []
    for project in projects:
        project_with_members = await get_project_with_members(project, str(user.id))
        result.append(project_with_members)
    return result


@project_router.get("/{project_id}", response_model=ProjectWithMemberPublic)
async def get_project(project_id: str, user: UserDep):
    membership = await crud.get_project_membership(project_id, str(user.id))
    if not membership:
        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")
    project = await crud.get_project_by_id(project_id)
    return await get_project_with_members(project, str(user.id))


@project_router.put("/{project_id}", response_model=ProjectWithMemberPublic)
async def update_project(project_id: str, project_in: ProjectUpdate, user: UserDep):
    membership = await crud.get_project_membership(project_id, str(user.id))
    if not membership:
        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")
    project = await crud.get_project_by_id(project_id)
    update_data = project_in.model_dump(exclude_unset=True)
    await crud.update_project(project_id, update_data)
    updated_project = await crud.get_project_by_id(project_id)
    return await get_project_with_members(updated_project, str(user.id))


@project_router.delete("/{project_id}")
async def delete_project(project_id: str, user: UserDep):
    membership = await crud.get_project_membership(project_id, str(user.id))
    if not membership:
        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")
    project = await crud.get_project_by_id(project_id)
    await crud.delete_project_members(project_id)
    await crud.delete_project(project_id)
    return {"message": "Project deleted successfully"}


@project_router.post("/{project_id}/members", response_model=ProjectWithMemberPublic)
async def add_project_member(project_id: str, member_data: dict, user: UserDep):
    """Add a member to a project (admin only)"""
    is_admin = await crud.check_user_is_admin(project_id, str(user.id))
    if not is_admin:
        raise HTTPException(
            status_code=403, detail="Only project admins can add members"
        )
    project = await crud.get_project_by_id(project_id)
    target_user = await crud.get_user_by_id(member_data["user_id"])
    if not target_user:
        raise HTTPException(
            status_code=404, detail=f"User {member_data['user_id']} not found"
        )
    existing_member = await crud.get_project_membership(
        project_id, member_data["user_id"]
    )
    if existing_member:
        raise HTTPException(
            status_code=400, detail="User is already a member of this project"
        )
    await crud.create_project_member(member_data)
    return await get_project_with_members(project, str(user.id))


@project_router.put(
    "/{project_id}/members/{user_id}", response_model=ProjectWithMemberPublic
)
async def update_project_member_role(
    project_id: str, user_id: str, role_data: dict, user: UserDep
):
    """Update a member's role in a project (admin only)"""
    is_admin = await crud.check_user_is_admin(project_id, str(user.id))
    if not is_admin:
        raise HTTPException(
            status_code=403, detail="Only project admins can update member roles"
        )
    project = await crud.get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")
    membership = await crud.get_project_membership(project_id, user_id)
    if not membership:
        raise HTTPException(
            status_code=404, detail="User is not a member of this project"
        )
    await crud.update_project_member_role(project_id, user_id, role_data["role"])
    return await get_project_with_members(project, str(user.id))


@project_router.delete(
    "/{project_id}/members/{user_id}", response_model=ProjectWithMemberPublic
)
async def remove_project_member(project_id: str, user_id: str, user: UserDep):
    """Remove a member from a project (admin only)"""
    is_admin = await crud.check_user_is_admin(project_id, str(user.id))
    if not is_admin:
        raise HTTPException(
            status_code=403, detail="Only project admins can remove members"
        )
    project = await crud.get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")
    membership = await crud.get_project_membership(project_id, user_id)
    if not membership:
        raise HTTPException(
            status_code=404, detail="User is not a member of this project"
        )
    await crud.delete_project_member(project_id, user_id)
    return await get_project_with_members(project, str(user.id))


@project_router.post("/{project_id}/invite", response_model=ProjectInvitePublic)
async def create_project_invite(
    project_id: str, invite_data: ProjectInviteCreate, user: UserDep
):
    is_admin = await crud.check_user_is_admin(project_id, str(user.id))
    if not is_admin:
        raise HTTPException(
            status_code=403, detail="Only project admins can create invites"
        )
    project = await crud.get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")
    invite = await crud.create_project_invite(project_id, invite_data.role)
    frontend_url = settings.FRONTEND_HOST
    invite_link = f"{frontend_url}/projects/join/{invite.token}"
    return ProjectInvitePublic(invite_link=invite_link, expires_at=invite.expires_at)


@project_router.post("/join/{invite_token}", response_model=ProjectWithMemberPublic)
async def join_project_by_invite(invite_token: str, user: UserDep):
    invite = await crud.get_project_invite_by_token(invite_token)
    if not invite:
        raise HTTPException(status_code=404, detail="Invalid or expired invite link")
    import time

    if invite.expires_at < int(time.time()):
        raise HTTPException(status_code=400, detail="Invite link has expired")
    project = await crud.get_project_by_id(invite.project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    existing_member = await crud.get_project_membership(invite.project_id, str(user.id))
    if existing_member:
        raise HTTPException(
            status_code=400,
            detail="You are already a member of this project",
        )
    member_data = {
        "project_id": invite.project_id,
        "user_id": str(user.id),
        "role": invite.role,
    }
    await crud.create_project_member(member_data)
    await crud.delete_project_invite(invite_token)
    return await get_project_with_members(project, str(user.id))
