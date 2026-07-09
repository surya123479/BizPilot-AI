from fastapi import FastAPI

app = FastAPI(
    title="BizPilot AI",
    version="1.0.0",
    description="AI Business Automation Platform"
)

@app.get("/")
def home():
    return {
        "project": "BizPilot AI",
        "status": "Running",
        "message": "Welcome to BizPilot AI 🚀"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }