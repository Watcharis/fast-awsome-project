from fastapi import APIRouter

from .users import router as users_router
from .items import router as items_router
from .poc_item_dependendcy import ItemDependencyHandlers

router = APIRouter()

# Include sub-routers under the v1 router
router.include_router(users_router, prefix="/users", tags=["users"])
router.include_router(items_router, prefix="/items", tags=["items"])
router.include_router(ItemDependencyHandlers.router, prefix="/item-depends", tags=["item-depends"])


# @router.get("/", summary="API v1 root")
# async def api_v1_root():
#     return {"message": "API v1 root"}
