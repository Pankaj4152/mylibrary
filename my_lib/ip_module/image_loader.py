from PIL import Image
import requests
from io import BytesIO
import os

class ImageLoader:
    def load(self, path_or_url):
        if path_or_url.startswith('http'):
            response = requests.get(path_or_url)
            return Image.open(BytesIO(response.content))
        elif os.path.exists(path_or_url):
            return Image.open(path_or_url)
        else:
            raise FileNotFoundError("Invalid image path or URL.")