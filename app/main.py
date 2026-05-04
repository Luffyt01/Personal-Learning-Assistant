from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config.settings import APP_NAME, DEBUG
from .api.endpoints.learning import router as learning_router

app = FastAPI(
    title=APP_NAME,
    description="A FastAPI app for personal learning assistant",
    docs_url="/docs" if DEBUG else None
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"]
)

# Include routers
app.include_router(learning_router, prefix="/api/v1/learn", tags=["learning"])


@app.get("/")
async def root():
    return {"message":"Welcome to Personal Learning Assistant API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000, reload=True)