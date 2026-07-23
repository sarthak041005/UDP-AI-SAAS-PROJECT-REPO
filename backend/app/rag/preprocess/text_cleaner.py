import re

class TextCleaner:
    def clean(self, text: str) -> str:
        # Replace multiple spaces with one
        text = re.sub(r"\s+", " ", text)

        # Remove leading/trailing spaces
        text = text.strip()

        return text
