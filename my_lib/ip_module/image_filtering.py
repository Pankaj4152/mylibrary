from PIL import ImageFilter as PILImageFilter

class ImageFiltering:
    def apply_gaussian_blur(self, image, radius=2):
        return image.filter(PILImageFilter.GaussianBlur(radius))

    def apply_edge_detection(self, image):
        return image.filter(PILImageFilter.FIND_EDGES)

    def apply_sharpen(self, image):
        return image.filter(PILImageFilter.SHARPEN)
