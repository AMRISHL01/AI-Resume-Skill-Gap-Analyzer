import docx  # type: ignore
from typing import Optional

class DocxParser:
    def __init__(self, file_path: Optional[str] = None, file_stream = None):
        self.file_path = file_path
        self.file_stream = file_stream

    def extract_text(self) -> str:
        """Extracts text from a DOCX file."""
        text = ""
        try:
            if self.file_stream:
                doc = docx.Document(self.file_stream)
            elif self.file_path:
                doc = docx.Document(self.file_path)
            else:
                raise ValueError("No file provided")

            for para in doc.paragraphs:
                text += para.text + "\n"
            
            return text
        except Exception as e:
            print(f"Error parsing DOCX: {e}")
            return ""
