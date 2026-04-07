from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import joblib
import os
import re

app = FastAPI(title="Ticket Classification API")

# Allow the frontend to talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the saved ML models
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    vectorizer = joblib.load(os.path.join(BASE_DIR, 'models', 'vectorizer.pkl'))
    model = joblib.load(os.path.join(BASE_DIR, 'models', 'model.pkl'))
except FileNotFoundError:
    vectorizer = None
    model = None

class TicketRequest(BaseModel):
    text: str

class TicketResponse(BaseModel):
    category: str
    priority: str

def clean_text(text: str) -> str:
    text = str(text).lower()
    return re.sub(r'[^a-z0-9\s]', '', text)

def assign_priority(text: str) -> str:
    text = str(text).lower()
    if any(word in text for word in ['urgent', 'crash', 'down', 'blocked']):
        return 'High'
    elif any(word in text for word in ['cancel', 'slow', 'refund', 'failed']):
        return 'Medium'
    return 'Low'

# --- NEW: Serve the UI ---
@app.get("/")
async def read_index():
    return FileResponse(os.path.join(BASE_DIR, 'index.html'))

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "models_loaded": vectorizer is not None}

@app.post("/api/predict", response_model=TicketResponse)
async def predict_ticket(request: TicketRequest):
    if vectorizer is None or model is None:
        raise HTTPException(status_code=500, detail="Models not loaded. Run src/export_model.py first.")
    
    cleaned_req = clean_text(request.text)
    if not cleaned_req.strip():
        return {"category": "Unknown", "priority": "Low"}

    X = vectorizer.transform([cleaned_req])
    pred = model.predict(X)[0]
    
    return {
        "category": str(pred),
        "priority": assign_priority(request.text)
    }
