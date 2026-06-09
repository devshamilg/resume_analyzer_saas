from typing import Annotated
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from schemas import AnalyzeResponse

router = APIRouter()

@router.get("/")
async def get_main_page():
    return FileResponse("templates/index.html")

@router.post("/api/analyze")
async def analyze_resume(resume: Annotated[UploadFile, File()]):
    return {"filename": resume.filename}