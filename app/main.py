from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import chatbot_route

app = FastAPI(title="AI Training Backend")

# Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(chatbot_route.router, prefix="/api", tags=["Chat"])

@app.get("/")
def root():
    return {"message": "🚀 AI Backend is running successfully"}
