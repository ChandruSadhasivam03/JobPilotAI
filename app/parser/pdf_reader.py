"""
PDF Reader Module

Responsible only for reading PDF files.
"""

from pathlib import Path

import pdfplumber

from app.core.logger import logger

from app.core.exceptions import *

from pypdf import PdfReader
from pypdf.errors import PdfReadError


class PDFReader:
    """Reads text from PDF resumes."""

    @staticmethod
    def extract_text(file_path: Path) -> str:
        """
        Extract text from all pages of a PDF.

        Args:
            file_path: Path to the PDF file.

        Returns:
            Complete text from the PDF.
        """
        if not file_path.exists():
            raise ResumeNotFoundError(f"Resume file not found: {file_path}")

        try:
            logger.info(f"Reading PDF: {file_path.name}")

            text = []

            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()

                    if page_text:
                        text.append(page_text)

            logger.info("PDF read successfully.")

            return "\n".join(text)


        except PdfReadError as e:

            raise ResumeParseError(

                f"Unable to parse resume: {file_path}"

            ) from e

