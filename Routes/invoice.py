from fastapi import APIRouter, UploadFile, File
from PIL import Image
from pdf2image import convert_from_bytes
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"/opt/homebrew/bin/tesseract"
router = APIRouter(prefix="/api")

@router.post("/ocr")
async def extract_file(file: UploadFile = File(...)):

    text = ""

    # IMAGE
    if file.content_type.startswith("image"):

        image = Image.open(file.file)

        text = pytesseract.image_to_string(image)

    # PDF
    elif file.content_type == "application/pdf":

        pdf_bytes = await file.read()

        pages = convert_from_bytes(pdf_bytes)

        for page in pages:
            text += pytesseract.image_to_string(page)

    else:
        return {
            "error": "Only image and PDF supported"
        }

    return {
        "filename": file.filename,
        "extracted_text": text
    }