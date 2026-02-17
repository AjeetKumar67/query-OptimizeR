from fastapi import FastAPI
from app.routers import optimizer

app = FastAPI(
    title="AI SQL Optimizer API",
    description="Optimizes SQL queries using Gemini LLM",
    version="1.0.0"
)

app.include_router(optimizer.router)
