import re
import unicodedata

class TextCleaner:
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Cleans and normalizes text properties.
        - Unicode normalization
        - Whitespace removal
        - Special character handling
        """
        if not text:
            return ""

        # Normalize unicode characters
        text = unicodedata.normalize("NFKD", text)

        # Replace tabs and newlines with space
        text = text.replace("\t", " ").replace("\n", " ")

        # Remove multiple spaces
        text = re.sub(r'\s+', ' ', text)

        # Remove non-ascii characters (optional, depending on requirement. Keeping accents is usually better)
        # text = text.encode('ascii', 'ignore').decode('utf-8')

        # Strip leading/trailing whitespace
        text = text.strip()

        return text
