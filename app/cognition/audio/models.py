from pydantic import BaseModel

class AudioCognition(BaseModel):
    domain: str
    status: str

    noise_floor: float
    current_level: float

    classification: str
    confidence: float

    timestamp: str