import os

def validate_image_path(path: str):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Invalid path: {path}")
    
validate_image_path("dog.jpg") 