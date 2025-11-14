from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.db import engine, Base, get_db
from app.config import settings
from app.schemas import HealthResponse
from app import api_auth, api_products, api_sales

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Shop Management System API",
    description="FastAPI backend for shop inventory and sales management",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(api_auth.router)
app.include_router(api_products.router)
app.include_router(api_sales.router)

@app.get("/health", response_model=HealthResponse)
def health_check():
    """Health check endpoint."""
    return {"status": "ok", "version": "1.0.0"}

@app.get("/")
def root():
    """Root endpoint."""
    return {
        "message": "Welcome to Shop Management System API",
        "docs": "/docs",
        "health": "/health"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
