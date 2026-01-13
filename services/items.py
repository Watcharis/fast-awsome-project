from repositories.db.profiles import ProfileRepository
from fastapi import HTTPException, status
from models.items import Item, CommonResponse, ItemResponse
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
# import logging

class ItemServices:
    def __init__(self, profile_repo:ProfileRepository):
        self.item_repository = ["item1", "item2"]
        self.profile_repository = profile_repo
        return
    
    async def get_items(self):
        get_items = self.item_repository
        try:
            profiles = await self.profile_repository.get_all()
            get_profile_specific_field = await self.profile_repository.get_profile_specific_field()
            # HINT : get_profile_specific_field is now a list of mappings (dict-like)
            ids = [profile.get("id") for profile in get_profile_specific_field]
            for p in profiles:
                profile = p.map_model()
                
                id = profile.id
                if not id:
                    continue
                
                get_profile_by_id = await self.profile_repository.get_by_id(id)
                # Todo : Handle the retrieved profile by id as needed
                if get_profile_by_id.id not in ids:
                    error_message = f"Profile ID {get_profile_by_id.id} not found in specific fields IDs"
                    error_detail = CommonResponse(code=status.HTTP_404_NOT_FOUND, status="failed", error_message=error_message)
                    # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=jsonable_encoder(error_detail))
                    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content=jsonable_encoder(error_detail))
                else:
                    print("get_profile_by_id :", get_profile_by_id)
                    
        except Exception as e:
            error_message = f"Error fetching profile by id {id}: {str(e)}"
            # raise an HTTPException (must derive from BaseException). Return structured detail similar to CommonResponse
            error_detail = CommonResponse(code=status.HTTP_500_INTERNAL_SERVER_ERROR, status="failed", error_message=error_message)
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=jsonable_encoder(error_detail))
            
        response = ItemResponse(code=status.HTTP_200_OK, status="success", error_message=None, data=get_items)
        return JSONResponse(status_code=status.HTTP_200_OK, content=jsonable_encoder(response.model_dump(exclude_none=True)))

    async def get_items_by_id(self, item_id: str):
        print("item_id :", item_id)
        get_items = self.item_repository
        if item_id in get_items:
            return True
        
        return False 

        