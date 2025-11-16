from PIL import Image

class ImageTransformer:
    def resize(self, image, width, height):
        return image.resize((width, height))

    def rotate(self, image, angle):
        return image.rotate(angle)

    def flip_horizontal(self, image):
        return image.transpose(Image.FLIP_LEFT_RIGHT)

    def normalize(self, image):
        return image.point(lambda p: p / 255.0)