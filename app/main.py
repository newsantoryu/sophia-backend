from fastapi import FastAPI

from app.api.cognition import router as cognition_router
from app.api.domains import router as domains_router
from app.api.observer import router as observer_router
from app.api.insights import router as insights_router

app = FastAPI(
        title="Sophia Backend",
        description="Backend API for Sophia, the personal assistant robot.",
        version="0.1.0"
    )

app.include_router(cognition_router, prefix="/cognition")   

@app.get("/")
def health():
    return {
        "name": "Sophia Backend",
        "status": "online"
    }

app.include_router(domains_router, prefix="/domains", tags=["Domains"])

app.include_router(observer_router, prefix="/observer", tags=["Observer"])

app.include_router(insights_router, prefix="/insights", tags=["Insights"])