from pydantic import BaseModel

class AnalyzeResponse(BaseModel):
    score: int
    verdict: str
    strengths: list[str]
    improvements: list[str]