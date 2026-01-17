"""
Invoice Extractor Service
"""

import logging
from typing import Dict, Any
import google.generativeai as genai
from pdf2image import convert_from_path

logger = logging.getLogger(__name__)

class InvoiceExtractor:
    """Multi-language invoice extractor"""
    
    def __init__(self):
        from app.config import settings
        genai.configure(api_key=settings.gemini_api_key)
        self.model = genai.GenerativeModel('gemini-pro-vision')
        logger.info("InvoiceExtractor initialized")
    
    def extract(self, file_path: str) -> Dict[str, Any]:
        """Extract invoice data"""
        try:
            # Convert PDF to images
            images = convert_from_path(file_path)
            
            # Extract from first page
            image = images[0] if images else None
            
            # Mock extraction
            return {
                "vendor": "Acme Corporation",
                "invoice_number": "INV-2024-0001",
                "date": "2024-01-15",
                "total_amount": 550.00,
                "line_items": [
                    {
                        "description": "Software License",
                        "quantity": 5,
                        "unit_price": 100.00,
                        "total": 500.00
                    }
                ],
                "confidence_score": 0.96
            }
        except Exception as e:
            logger.error(f"Extraction failed: {e}")
            raise
