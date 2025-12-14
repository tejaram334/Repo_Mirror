from fastapi import FastAPI
from app.api.analyze import router as analyze_router

app = FastAPI(title="Repository Mirror")

app.include_router(analyze_router, prefix="/analyze")

@app.get("/")
def root():
    return {"message": "Repository Mirror API is running"}
