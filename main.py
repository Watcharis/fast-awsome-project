from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
import logging
from logger import configure_logging, LogLevels
from repositories.db.mysql import DbAsyncSession
from repositories.db.profiles import Profiles, ProfileRepository
from sqlalchemy import select, text, func
from routers.api_v1 import router as api_v1_router
import uvicorn
# Register the function-based HTTP middleware correctly
from middleware.middleware import display_time_header
from repositories.cache.redis import create_redis_client

# logging.basicConfig(
#     level=logging.INFO,
#     format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
# )

# logger = logging.getLogger("fastapi")

configure_logging(LogLevels.info)

app = FastAPI()


origins = [
    "http://localhost.tiangolo.com",
    "https://localhost.tiangolo.com",
    "http://localhost",
    "http://localhost:8080",
]

# Register the function-based HTTP middleware correctly
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.middleware("http")(display_time_header)

# include grouped routers
app.include_router(api_v1_router, prefix="/api/v1")


@app.get("/health")
async def root(session: DbAsyncSession, redis=Depends(create_redis_client)):
# async def root(session: AsyncSession = Depends(get_db_session)):
    logging.info("start root path..!!")
    
    # TODO: Example usage of ProfileRepository
    profile_repositories = ProfileRepository(session)

    get_all = await profile_repositories.get_all()
    profile_list = [p.map_model() for p in get_all]

    return {"message": "Service is healthy..!", "data": profile_list}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)