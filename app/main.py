from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import GROQ_API_KEY

app = FastAPI(
    title="Mini-RAG-API",
    description="سرویس پرسش‌وپاسخ هوشمند از اسناد (PDF/TXT) با معماری RAG",
    version="1.0.0"
)

# فعالسازی Cors
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message":"به Mini-RAG-API خوش امدید"}

@app.get("/health")
def health_check():
    return{
        "status" : "ok",
        "groq_key_loaded" : GROQ_API_KEY is not None
    }