from fastapi import APIRouter, HTTPException, status, Query, Path, Body, Depends
from typing import Annotated
from services.items import ItemServices
from models.items import Item, CommonResponse, ItemResponse
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from repositories.db.mysql import DbAsyncSession
from repositories.db.profiles import ProfileRepository

router = APIRouter()

# Create a single instance of ItemServices to share across endpoints
# item_service = ItemServices()
def get_item_service(session:DbAsyncSession):
    profile_repository = ProfileRepository(session)
    return ItemServices(profile_repository)

item_service_dependency = Annotated[ItemServices, Depends(get_item_service)]


@router.get("/list", summary="List items")
async def list_items(item_service:item_service_dependency):
    """Get all items from the service."""
    get_items = await item_service.get_items()
    # return {"items": get_items}
    return get_items


@router.get("/get/{item_id}", summary="Get item by id")
async def get_item(item_id: str, item_service:item_service_dependency):
    """Get a single item by id."""
    if not item_service.get_items_by_id(item_id):
        response_error = dict()
        response_error["code"] = status.HTTP_404_NOT_FOUND
        response_error["status"] = "failed"
        response_error["error_message"] = "Item not found"

        # raise HTTPException(
        #     status_code=status.HTTP_404_NOT_FOUND,
        #     detail=response_error,
        #     headers={"X-Error": "Item not found"}
        # )
        return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content=response_error, headers={"X-Error": "Item not found"})
    
    return {"item": {"id": item_id, "name": f"item{item_id}"}}


@router.get("/poc-annotate", summary="Query Parameter and String Validations")
async def poc_query_parameter_annotate(item_service:item_service_dependency, q: Annotated[str | None, Query(min_length=3, max_length=5, pattern="[a-zA-Z0-9]+$")] = None, short: bool = False):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q, "short": short})
    return results


@router.get("/poc-path-annotate/{item_id}")
def poc_path_paramter_annotate(item_id: Annotated[int, Path(title="The ID of the item to get", gt=0, le=100)], item_service:item_service_dependency):
    results = {"item_id": item_id}
    return results


@router.post("/create", summary="Create new item", response_model=ItemResponse, response_model_exclude_none=True, status_code=status.HTTP_201_CREATED)
async def create_item(item: Annotated[
    Item,
    None
    # Body(
    #     openapi_examples={
    #         "normal": {
    #             "summary": "A normal example",
    #             "description": "A **normal** item works correctly.",
    #             "value": {
    #                 "name": "Foo",
    #                 "description": "A very nice Item",
    #                 "price": 35.4,
    #                 "tax": 3.2,
    #             },
    #         },
    #         "converted": {
    #             "summary": "An example with converted data",
    #             "description": "FastAPI can convert price `strings` to actual `numbers` automatically",
    #             "value": {
    #                 "name": "Bar",
    #                 "price": "35.4",
    #             },
    #         },
    #         "invalid": {
    #             "summary": "Invalid data is rejected with an error",
    #             "value": {
    #                 "name": "Baz",
    #                 "price": "thirty five point four",
    #             },
    #         },
    #     }
    # )
    ], item_service:item_service_dependency) -> ItemResponse:

    """
    Create an item with all the information:

    - **name**: each item must have a name
    - **description**: a long description
    - **price**: required
    - **tax**: if the item doesn't have tax, you can omit this
    - **tags**: a set of unique tag strings for this item
    """

    if item.tax > 5:
        response_error = CommonResponse(code=400, status="failed", error_message="tax is invalid value")
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content=jsonable_encoder(response_error))

    print("request body item :",  item)
    # build a Pydantic response model and dump it to dict (exclude None fields)
    response_model = ItemResponse(code=status.HTTP_201_CREATED, status="success", data=item)
    # return JSONResponse(status_code=status.HTTP_201_CREATED, content=response_model.model_dump(exclude_none=True))
    return response_model


store_items = {
    "foo": {"name": "Foo", "price": 50.2},
    "bar": {"name": "Bar", "description": "The bartenders", "price": 62, "tax": 20.2},
    "baz": {"name": "Baz", "description": None, "price": 50.2, "tax": 10.5, "tags": []},
}

@router.put(
    "/update/{item_id}", 
    summary="Update new item",
    response_model=ItemResponse, 
    response_model_exclude_none=True,
    status_code=status.HTTP_200_OK
)
async def update_item(
    item_id: Annotated[str, Path(title="The ID of the item to get", min_length=1,max_length=255, pattern="[a-zA-Z0-9-]+$")], 
    item:Item,
    item_service:item_service_dependency):

    # update_item_encoded = jsonable_encoder(item)
    # print("update_item_encoded :", update_item_encoded)
    # store_items[item_id] = update_item_encoded
    # print("store_items :", store_items)


    stored_item_data = store_items[item_id]
    stored_item_model = Item(**stored_item_data)
    print("stored_item_data :", stored_item_data)
    print("stored_item_model :", stored_item_model)

    update_data = item.model_dump(exclude_unset=True)
    print("update_data :", update_data)
    
    updated_item = stored_item_model.model_copy(update=update_data)
    print("updated_item :", updated_item)

    store_items[item_id] = jsonable_encoder(updated_item)

    response = ItemResponse(code=status.HTTP_200_OK, status="success", data=updated_item)

    # return JSONResponse(status_code=status.HTTP_200_OK, content=jsonable_encoder(response.model_dump(exclude_none=True)))
    return response



