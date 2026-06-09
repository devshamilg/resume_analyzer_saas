from pydantic import BaseModel

class AnalyzeResponse(BaseModel):
    score: int
    verdict: str
    strengths: str
    verdict: str