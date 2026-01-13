from fastapi import APIRouter

router = APIRouter()


@router.get("/get-user", summary="List users")
async def list_users():
    """Return a small sample list of users."""
    return {"users": ["alice", "bob"]}


@router.get("/{user_id}", summary="Get user by id")
async def get_user(user_id: int):
    return {"user": {"id": user_id, "name": f"user{user_id}"}}
