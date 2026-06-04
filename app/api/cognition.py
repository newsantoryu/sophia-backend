from fastapi import APIRouter

from app.cognition.audio.service import AudioCognitionService
from app.cognition.power.service import PowerCognitionService

router = APIRouter()

@router.get("/audio", tags=["cognition"])
def get_audio_cognition():
    service = AudioCognitionService()
    return service.get_state()

@router.get("/power", tags=["cognition"])
def power_cognition():
    return PowerCognitionService().get_state()


