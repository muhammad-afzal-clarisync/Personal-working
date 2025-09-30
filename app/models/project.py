from pydantic import BaseModel, Field

class ProjectRequest(BaseModel):
    description: str = Field(..., min_length=5, max_length=5000)

class ProjectResponse(BaseModel):
    suggestion: str
    cost_estimate: float
    site: str
