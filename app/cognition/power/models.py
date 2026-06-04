from pydantic import BaseModel

class PowerCognition(BaseModel):

    domain: str
    status: str

    pc_online: bool

    power_state: str

    smart_plug_connected: bool

    automation_enabled: bool

    confidence: float