from fastapi import APIRouter, Request, HTTPException
from app.models.project import ProjectRequest, ProjectResponse
from app.services.project_service import saveDataPinecone
from app.services.project_service import singleProjectSuggestions
from pydantic import BaseModel, Field
from app.agents.project_agent import analyze_project

router = APIRouter()


@router.post("/saveDataPinecone")
def saveDataPinecone1( )  :
    try: 
        return saveDataPinecone()
    except Exception as e:
        # Surface a clean error to the client
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/getSingleProjectSuggestions1122" )
def getSingleProjectSuggestions1122( )  :
    try: 
        return singleProjectSuggestions()
    except Exception as e:
        # Surface a clean error to the client
        raise HTTPException(status_code=500, detail=str(e))
    
    
class AnalyzeInput(BaseModel):
    title: str = Field(..., min_length=3)
    scope_of_work: str = Field(..., min_length=10)
    conversation_id: str = Field(default="default-session")  # pass a real id from FE

@router.post("/single-project-suggestions")
def analyze(input: AnalyzeInput):
     
    result = analyze_project(
        conversation_id=input.conversation_id,
        title=input.title,
        scope_of_work=input.scope_of_work
    )
    return result
