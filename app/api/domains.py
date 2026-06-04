from fastapi import APIRouter

from app.domains.service import DomainService

router = APIRouter()

@router.get("")
def list_domains():
    service = DomainService()
    return service.list_domains()