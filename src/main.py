from fastapi import FastAPI
from src.capture.session_manager import router as session_router
from src.archive.community_archive import router as archive_router
from src.transmission.learning_session import router as transmission_router
from src.services.llama import router as llama_router

app = FastAPI(title="Knowledge.Preserve", version="0.1.0")

# Include routers
app.include_router(session_router, prefix="/api/session", tags=["session"])
app.include_router(archive_router, prefix="/api/archive", tags=["archive"])
app.include_router(transmission_router, prefix="/api/transmission", tags=["transmission"])
app.include_router(llama_router, prefix="/api/llama", tags=["llama"])

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "sessions_active": 0,
        "objects_archived": 0,
        "holders_registered": 0
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)