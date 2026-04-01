from fastapi import APIRouter
from apis.descriptive_stat_apis.descriptive_stat_apis import router as descriptive_router

api_router = APIRouter()

api_router.include_router(
    descriptive_router,
    prefix="/descriptive",
    tags=["Descriptive Statistics"]
)