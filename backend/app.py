from fastapi import FastAPI
from routes.upload import router as upload_router

app = FastAPI(
    title="Forensic Evidence Management API",
    version="1.0.0"
)

app.include_router(upload_router)


@app.get("/")
def home():
    return {
        "status": "Running",
        "message": "Forensic Evidence Management API"
    }
