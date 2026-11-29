
from fastapi import FastAPI

app = FastAPI(
    title="AI Banking Employee",
    description="Conversational AI Banking System",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Banking Employee!"
    }

@app.get("/health")
def health():
    return {
        "status": "Backend is running"
    }
