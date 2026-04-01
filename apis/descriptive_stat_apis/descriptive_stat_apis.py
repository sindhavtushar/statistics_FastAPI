from fastapi import APIRouter, Query
from typing import List

router = APIRouter()

@router.get("/")
def read_root():
    return {"msg":"descriptive stat API is running!"}

@router.get("/mean")
def calculate_mean(numbers: List[float] = Query(...)):
    print(numbers)
    return {"mean": sum(numbers) / len(numbers)}

@router.get("/sum")
def calculate_sum(numbers: List[float] = Query(...)):
    return {"sum": sum(numbers)}

