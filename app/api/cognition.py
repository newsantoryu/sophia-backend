from fastapi import APIRouter

from app.cognition.audio.service import AudioCognitionService

router = APIRouter()

@router.get("/audio", tags=["cognition"])
def get_audio_cognition():
    service = AudioCognitionService()
    return service.get_state()