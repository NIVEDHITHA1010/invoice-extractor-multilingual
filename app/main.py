"""
Invoice Extractor - Main entry point
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
import logging
from app.config import settings
from app.services.invoice_extractor import InvoiceExtractor

logging.basicConfig(level=getattr(logging, settings.log_level))
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Invoice Extractor",
    description="Multi-language invoice extraction",
    version="0.1.0"
)

extractor = InvoiceExtractor()

class ExtractionResponse(BaseModel):
    vendor: str
    invoice_number: str
    date: str
    total_amount: float
    line_items: list
    confidence_score: float

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/api/v1/extract", response_model=ExtractionResponse)
async def extract(file: UploadFile = File(...)):
    """Extract invoice data"""
    try:
        result = extractor.extract(file)
        return result
    except Exception as e:
        logger.error(f"Extraction failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
