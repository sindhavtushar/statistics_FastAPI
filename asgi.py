from fastapi import FastAPI
from apis.api import api_router

app = FastAPI(title="Statistics API")

app.include_router(api_router)