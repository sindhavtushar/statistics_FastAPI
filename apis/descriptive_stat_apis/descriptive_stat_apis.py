from fastapi import APIRouter, Query
from typing import List
from py_statistics import descriptive_stats as destat

router = APIRouter()

@router.get("/")
def read_root():
    return {"msg":"descriptive stat API is running!"}

@router.get("/mean")
def calculate_mean(numbers: List[float] = Query(...)):
    return {"mean": destat.mean(numbers)}

@router.get("/sum")
def calculate_sum(numbers: List[float] = Query(...)):
    return {"sum": destat.total(numbers)}

@router.get("/median")
def calculate_median(numbers: List[float] = Query(...)):
    return {"median": destat.median(numbers)}

@router.get("/mode")
def calculate_mode(numbers: List[float] = Query(...)):
    return {"mode": destat.mode(numbers)}