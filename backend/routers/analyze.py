from fastapi import APIRouter, UploadFile, File
import pandas as pd

from services.finance_engine import analyze_financials
from services.llm_service import generate_financial_insights

router = APIRouter(prefix="/analyze", tags=["Financial Analysis"])

@router.post("/")
async def analyze_file(file: UploadFile = File(...)):
    df = pd.read_csv(file.file)

    analysis = analyze_financials(df)

    # AI layer (safe)
    ai_output = generate_financial_insights(analysis["summary"])

    return {
        **analysis,
        "insights": ai_output["insights"],
        "recommendations": ai_output["recommendations"],
    }
