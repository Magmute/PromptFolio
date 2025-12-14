from fastapi import APIRouter, HTTPException

from app.api.deps import UserDep
from app.api.schemes import UserPublic, UserUpdate
from app.api.crud import update_user_by_id

user_router = APIRouter(prefix="/user", tags=["user"])


@user_router.get("/profile", response_model=UserPublic)
async def get_current_user_profile(user: UserDep):
    """Get current user profile"""
    return UserPublic(
        id=str(user.id),
        name=user.name,
        avatar=user.avatar,
        email=getattr(user, 'email', ''),
        phone=getattr(user, 'phone', ''),
        bio=getattr(user, 'bio', ''),
        first_name=getattr(user, 'first_name', ''),
        last_name=getattr(user, 'last_name', ''),
        country=getattr(user, 'country', ''),
        city_state=getattr(user, 'city_state', ''),
        postal_code=getattr(user, 'postal_code', ''),
        tax_id=getattr(user, 'tax_id', ''),
        facebook_url=getattr(user, 'facebook_url', ''),
        twitter_url=getattr(user, 'twitter_url', ''),
        linkedin_url=getattr(user, 'linkedin_url', ''),
        instagram_url=getattr(user, 'instagram_url', '')
    )


@user_router.put("/profile", response_model=UserPublic)
async def update_current_user_profile(user_update: UserUpdate, user: UserDep):
    """Update current user profile"""
    update_data = user_update.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    updated_user = await update_user_by_id(str(user.id), update_data)
    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")
    return UserPublic(
        id=str(updated_user.id),
        name=updated_user.name,
        avatar=updated_user.avatar,
        email=getattr(updated_user, 'email', ''),
        phone=getattr(updated_user, 'phone', ''),
        bio=getattr(updated_user, 'bio', ''),
        first_name=getattr(updated_user, 'first_name', ''),
        last_name=getattr(updated_user, 'last_name', ''),
        country=getattr(updated_user, 'country', ''),
        city_state=getattr(updated_user, 'city_state', ''),
        postal_code=getattr(updated_user, 'postal_code', ''),
        tax_id=getattr(updated_user, 'tax_id', ''),
        facebook_url=getattr(updated_user, 'facebook_url', ''),
        twitter_url=getattr(updated_user, 'twitter_url', ''),
        linkedin_url=getattr(updated_user, 'linkedin_url', ''),
        instagram_url=getattr(updated_user, 'instagram_url', '')
    )
