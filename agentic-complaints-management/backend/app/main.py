from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.core.config import settings
from backend.app.core.database import Base, engine
from backend.app.api import complaints, agents, review, audit, metrics, seed
import os

# Initialize DB Tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Clearview Retail Bank - Agentic Complaints Management",
    description="Enterprise-grade Agentic Complaints Management backend with 4 specialist agents, MCP tools, and deterministic governance.",
    version="1.0.0"
)

# CORS Middleware for Next.js Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Routers
app.include_router(complaints.router, prefix=f"{settings.API_V1_STR}/complaints", tags=["Complaints"])
app.include_router(agents.router, prefix=f"{settings.API_V1_STR}/agents", tags=["Agents"])
app.include_router(review.router, prefix=f"{settings.API_V1_STR}/review", tags=["Human Review"])
app.include_router(audit.router, prefix=f"{settings.API_V1_STR}/audit", tags=["Audit Trail"])
app.include_router(metrics.router, prefix=f"{settings.API_V1_STR}/metrics", tags=["KPI Metrics"])
app.include_router(seed.router, prefix=f"{settings.API_V1_STR}/seed", tags=["Database Seed"])

@app.get("/")
def root():
    return {
        "service": "Clearview Retail Bank Agentic Complaints API",
        "status": "HEALTHY",
        "version": "1.0.0",
        "docsUrl": "/docs"
    }
