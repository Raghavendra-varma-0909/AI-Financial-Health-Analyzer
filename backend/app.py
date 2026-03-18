from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers.upload import router as upload_router
from routers.analyze import router as analyze_router

app = FastAPI(
    title="Financial Health Assessment Tool",
    description="AI-powered financial analysis for SMEs",
    version="1.0.0"
)

# ✅ CORS (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # React dev server
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router)
app.include_router(analyze_router)

@app.get("/")
def root():
    return {"status": "Backend is running 🚀"}
