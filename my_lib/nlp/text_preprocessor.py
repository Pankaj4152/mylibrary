import re

class TextPreprocessor:
    

    def clean_text(self, text):
        
        if not isinstance(text, str):
            raise ValueError("Input must be a string.")

        text = text.lower()
        text = re.sub(r"[^\w\s]", "", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text
