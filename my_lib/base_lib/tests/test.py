from ip_module.image_loader import ImageLoader
from ip_module.image_transformer import ImageTransformer
from ip_module.image_filtering import ImageFiltering
from utils.logger import get_logger

logger = get_logger("main")

try:
    img = ImageLoader().load("cat image2.jpg")
    transformed = ImageTransformer().resize(img, 128, 128)
    filtered = ImageFiltering().apply_gaussian_blur(transformed)
    filtered.save("processed_cat.jpg")  # Save the final result
    logger.info("Image processing completed successfully.")
except Exception as e:
    logger.error(f"Processing failed: {str(e)}")