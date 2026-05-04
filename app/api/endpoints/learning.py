from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.integrations.openai_client import OpenAIClient

router = APIRouter()

class ExplainRequest(BaseModel):
    topic: str
    complexity: str = "beginner"

@router.post("/explain")
async def explain_concept(request: ExplainRequest):
    # Concept Explanation Endpoint
    try:
        client = OpenAIClient()
        explanation = await client.explain_concept(request.topic, request.complexity)
        return {
            "topic": request.topic,
            "complexity": request.complexity,
            "explanation": explanation
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))