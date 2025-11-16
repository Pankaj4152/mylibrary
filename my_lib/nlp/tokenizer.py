import re

class Tokenizer:

    def tokenize_words(self, text):
        
        if not isinstance(text, str):
            raise ValueError("Input must be a string.")

        # Basic word tokenization using whitespace
        return text.strip().split()

    def tokenize_sentences(self, text):
        
        if not isinstance(text, str):
            raise ValueError("Input must be a string.")

        # Simple sentence tokenization using punctuation
        sentences = re.split(r'(?<=[.!?]) +', text.strip())
        return [s.strip() for s in sentences if s]

