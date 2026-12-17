from fastapi import FastAPI
from app.api.endpoints.health import router as helth_router
from app.api.endpoints.chat import router as chat_router

app = FastAPI(
    title="Personal AI Portfolio",
    description="AI-powered Recruiter Assistant",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Personal AI Portfolio"
    }
    
app.include_router(helth_router)
app.include_router(chat_router)