from typing import Optional

class TxtParser:
    def __init__(self, file_path: Optional[str] = None, file_stream = None):
        self.file_path = file_path
        self.file_stream = file_stream

    def extract_text(self) -> str:
        """Extracts text from a TXT file."""
        try:
            file_path = self.file_path
            if self.file_stream:
                return self.file_stream.read().decode("utf-8")
            elif file_path:
                with open(file_path, "r", encoding="utf-8") as f:
                    return f.read()
            else:
                raise ValueError("No file provided")
        except Exception as e:
            print(f"Error parsing TXT: {e}")
            return ""
