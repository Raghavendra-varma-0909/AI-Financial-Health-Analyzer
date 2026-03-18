from fastapi import APIRouter, UploadFile, File, Depends
import pandas as pd
from sqlalchemy.orm import Session
from database import get_db
from models.models import UploadedFile

router = APIRouter(prefix="/upload", tags=["Upload"])

@router.post("/")
def upload_file(file: UploadFile = File(...), db: Session = Depends(get_db)):
    df = pd.read_csv(file.file)

    uploaded = UploadedFile(filename=file.filename)
    db.add(uploaded)
    db.commit()

    return {
        "filename": file.filename,
        "rows": df.shape[0],
        "columns": df.shape[1],
        "column_names": list(df.columns),
        "preview": df.head(3).to_dict(orient="records")
    }
