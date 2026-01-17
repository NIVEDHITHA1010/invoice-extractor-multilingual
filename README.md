# Multi-Language Invoice Extractor Using Gemini Pro

Enterprise-grade invoice processing system powered by Google Gemini Pro with OCR capabilities for automated data extraction from invoices in multiple languages, supporting various document formats and complex layouts.

## 🎯 Problem Statement

Finance teams struggle with invoice processing:
- **Manual Data Entry**: 60% of time spent on extraction
- **Language Barriers**: Invoices from global suppliers in multiple languages
- **Format Diversity**: Each vendor uses different templates
- **Error Rate**: Manual entry averages 2-3% error rate
- **Compliance**: Audit trails and data validation required

**Solution**: AI-powered multi-language invoice extraction with structured output and confidence scoring.

---

## 🏗 Architecture

```
┌────────────────────┐
│  Invoice Upload    │
│  (PDF/Image)       │
└────────┬───────────┘
         │
    ┌────▼──────────────────┐
    │ Image Preprocessing    │
    │ - OCR preparation      │
    │ - Enhancement          │
    └────┬──────────────────┘
         │
    ┌────▼──────────────────┐
    │ OCR + Vision          │
    │ (Gemini Pro Vision)    │
    │ - Text extraction      │
    │ - Table detection      │
    │ - Item detection       │
    └────┬──────────────────┘
    
    ┌────▼──────────────────┐
    │ Language Detection     │
    │ (Auto-detect)          │
    └────┬──────────────────┘
         │
    ┌────▼──────────────────┐
    │ Field Extraction       │
    │ (Gemini Analysis)      │
    │ - Vendor info          │
    │ - Invoice number       │
    │ - Line items           │
    │ - Tax & totals         │
    │ - Dates                │
    └────┬──────────────────┘
         │
    ┌────▼──────────────────┐
    │ Validation & Matching  │
    │ - Duplicate detection  │
    │ - Cross-check sums     │
    └────┬──────────────────┘
         │
    ┌────▼──────────────────┐
    │ Structured Output      │
    │ (JSON/CSV)             │
    │ + Confidence scores    │
    └────▼──────────────────┘
```

---

## 🛠 Tech Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **LLM** | Google Gemini Pro Vision | Latest |
| **OCR** | Gemini Vision API | Latest |
| **Document Processing** | pdf2image / Pillow | Latest |
| **Web Framework** | FastAPI | 0.104.0+ |
| **Database** | PostgreSQL / MongoDB | Latest |
| **Storage** | AWS S3 / GCS | Latest |
| **Frontend** | React / Streamlit | Latest |

---

## 🔄 Flow

1. **Document Upload**: Accept PDF/images
2. **Preprocessing**: Enhance image quality
3. **OCR + Vision**: Extract text and structure
4. **Language Detection**: Identify language
5. **Field Extraction**: Parse invoice fields
6. **Validation**: Cross-check data
7. **Output**: Structured JSON export

---

## 📋 Setup

```bash
git clone https://github.com/yourusername/invoice-extractor-multilingual.git
cd invoice-extractor-multilingual

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt

cp .env.example .env
# GEMINI_API_KEY=your-key

python app/main.py
```

---

## 🚀 Usage

```python
from app.services.invoice_extractor import InvoiceExtractor

extractor = InvoiceExtractor()

result = extractor.extract("invoice.pdf")
print(result["vendor"])
print(result["line_items"])
print(result["total_amount"])
print(result["confidence_score"])
```

---

## 📊 Output Example

```json
{
  "vendor": "Acme Corporation",
  "invoice_number": "INV-2024-0001",
  "date": "2024-01-15",
  "due_date": "2024-02-15",
  "line_items": [
    {
      "description": "Software License",
      "quantity": 5,
      "unit_price": 100.00,
      "total": 500.00
    }
  ],
  "subtotal": 500.00,
  "tax": 50.00,
  "total": 550.00,
  "language": "en",
  "confidence_score": 0.96
}
```

---

**Process invoices in any language. Automate finance workflows.**
