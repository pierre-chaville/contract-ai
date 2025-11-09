"""FastAPI application entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from apps.api.routers import health, storage

app = FastAPI(
    title="Contract AI API",
    description="Legal contract management with AI",
    version="0.1.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, tags=["health"])
app.include_router(storage.router, prefix="/storage", tags=["storage"])


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Contract AI API", "version": "0.1.0"}


