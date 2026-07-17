"""
PDF Text Extraction Service
---------------------------
Reads uploaded PDF files and extracts all text.

Library:
    PyMuPDF (fitz)

Author:
    Tick-It AI Backend
"""

import fitz
from pathlib import Path


class PDFReader:
    """
    Service responsible for extracting
    text from PDF documents.
    """

    @staticmethod
    def extract_text(pdf_path: str) -> str:
        """
        Extract all text from a PDF.

        Args:
            pdf_path (str):
                Path of the PDF file.

        Returns:
            str:
                Extracted text.
        """

        pdf_path = Path(pdf_path)

        if not pdf_path.exists():
            raise FileNotFoundError(
                f"File not found: {pdf_path}"
            )

        text = ""

        try:
            document = fitz.open(pdf_path)

            for page in document:
                text += page.get_text("text")
                text += "\n"

            document.close()

        except Exception as e:
            raise Exception(
                f"Unable to read PDF: {str(e)}"
            )

        return text.strip()

    @staticmethod
    def extract_page_count(pdf_path: str) -> int:
        """
        Returns total number of pages.
        """

        document = fitz.open(pdf_path)
        pages = len(document)
        document.close()

        return pages

    @staticmethod
    def extract_metadata(pdf_path: str):
        """
        Returns PDF metadata.
        """

        document = fitz.open(pdf_path)

        metadata = document.metadata

        document.close()

        return metadata
    