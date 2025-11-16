class ImageProcessingError(Exception):
    """Base class for exceptions in this module."""
    pass

class InvalidImageFormat(ImageProcessingError):
    pass