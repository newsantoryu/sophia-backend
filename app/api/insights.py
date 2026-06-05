from fastapi import APIRouter

from app.insights.service import InsightService

router = APIRouter()

@router.get("/latest")
def latest_insights():
    return InsightService().latest()
