from fastapi import APIRouter

from app.observer.service import ObserverService

router = APIRouter()

@router.get("/context")
def observer_context():
    service = ObserverService()
    return service.current_context()