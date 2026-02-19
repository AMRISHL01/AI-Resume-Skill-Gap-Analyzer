import PyPDF2  # type: ignore
from typing import Optional

class PDFParser:
    def __init__(self, file_path: Optional[str] = None, file_stream = None):
        self.file_path = file_path
        self.file_stream = file_stream

    def extract_text(self) -> str:
        """Extracts text from a PDF file."""
        text = ""
        try:
            if self.file_stream:
                reader = PyPDF2.PdfReader(self.file_stream)
            elif self.file_path:
                reader = PyPDF2.PdfReader(self.file_path)
            else:
                raise ValueError("No file provided")

            for page in reader.pages:
                text += page.extract_text() + "\n"
            
            return text
        except Exception as e:
            print(f"Error parsing PDF: {e}")
            return ""
