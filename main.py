from fastapi import FastAPI

app = FastAPI(
    title="Health API",
    description="My first FastAPI project",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Health API"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "API is running successfully"
    }

@app.get("/status")
def get_status():
    return {
        "application": "Health API",
        "status": "active"
    }