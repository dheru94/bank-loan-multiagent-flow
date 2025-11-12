"""
PDF Extraction Utility
----------------------
Handles OCR or text parsing from PDFs and extracts key fields.
"""

import re
import pdfplumber


import pdfplumber

def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

