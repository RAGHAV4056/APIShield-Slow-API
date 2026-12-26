from fastapi import FastAPI, Response
from pydantic import BaseModel
import asyncio
app = FastAPI(title="APIShield Slow API", description="A controlled slow-response API for APIShield performance monitoring.", version="1.0.0",
    docs_url="/docs", redoc_url="/redoc")
class APIResponse(BaseModel):
    status: str
    api: str
    message: str
@app.get("/", tags=["General"])
async def root():
    return {"name": "APIShield Slow API", "status": "running", "version": "1.0.0"}
@app.get("/api/slow", response_model=APIResponse, tags=["API Endpoints"], summary="Slow API endpoint")
async def slow_api(response: Response):
    await asyncio.sleep(4)
    response.headers["Cache-Control"] = "no-store"
    return {"status": "success", "api": "slow", "message": "Slow API response"}
@app.get("/health", tags=["Monitoring"])
async def health_check():
    return {"status": "healthy"}