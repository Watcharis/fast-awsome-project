from fastapi import APIRouter, HTTPException, status, Query, Path, Body, Depends
from services.items import ItemServices
from typing import Annotated
from fastapi.responses import JSONResponse

# router = APIRouter()

class ItemDependencyHandlers:

    router = APIRouter()

    def get_item_service():
        return ItemServices()
    
    item_service_dependency = Annotated[ItemServices, Depends(get_item_service)]

    def __init__(self, item_service: ItemServices):
        super().__init__()

    @router.get("/list", summary="List items")
    async def list_items(item_service: item_service_dependency):
        """Get all items from the service."""
        get_items = await item_service.get_items()
        return {"items": get_items}
    

    @router.get("/get/{item_id}", summary="Get item by id")
    async def get_item(item_id: str, item_service: item_service_dependency):
        """Get a single item by id."""
        if not item_service.get_items_by_id(item_id):
            response_error = dict()
            response_error["code"] = status.HTTP_404_NOT_FOUND
            response_error["status"] = "failed"
            response_error["error_message"] = "Item not found"

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=response_error,
                headers={"X-Error": "Item not found"}
            )
            # return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content=response_error, headers={"X-Error": "Item not found"})
        
        return {"item": {"id": item_id, "name": f"item{item_id}"}}