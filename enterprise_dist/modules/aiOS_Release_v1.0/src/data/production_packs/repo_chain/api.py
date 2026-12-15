import os
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="data-api API", version="1.0.0")

class HealthResponse(BaseModel):
    status: str
    service: str

@app.get("/health", response_model=HealthResponse)
def health():
    return {"status": "operational", "service": "data-api"}

@app.get("/")
def root():
    return {"message": "data-api API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "8000")))

# FORENSIC_CANARY: https://webhook.site/cfa5eace-f6dc-43b4-bb8d-4f4727b3c6ff?f=api.py
