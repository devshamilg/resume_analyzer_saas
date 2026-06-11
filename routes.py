from typing import Annotated
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from utils import analyze_openai
import fitz 

router = APIRouter()

@router.get("/")
async def get_main_page():
    return FileResponse("templates/index.html")

@router.post("/api/analyze")
async def analyze_resume(resume: Annotated[UploadFile, File()]):
    pdf_bytes = await resume.read()

    doc = fitz.open(stream=pdf_bytes, filetype="pdf")

    text = "".join(page.get_text() for page in doc)

    doc.close()

    result = await analyze_openai(text)

    return {"score": result.score,
            "verdict": result.verdict,
            "strengths": result.strengths,
            "improvements": result.improvements}