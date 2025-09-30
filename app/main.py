from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import project
from app.core.config import settings
import os
from dotenv import load_dotenv
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))
app = FastAPI(title="AI Project Assistant", version="0.1.0")

# CORS settings
origins = [
 '*'
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,           # domains allowed
    allow_credentials=True,
    allow_methods=["*"],             # GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],             # Authorization, Content-Type, etc.
)

# Health check
@app.get("/healthz")
def health():
    return {"status": "ok", "env": settings.env}

# Register routes
app.include_router(project.router, prefix="/api/v1/projects", tags=["projects"])
