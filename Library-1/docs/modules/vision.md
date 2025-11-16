# Vision Module Documentation

## Overview

The Vision module of the `mystacklib` library provides a set of functionalities for computer vision tasks. It is designed to facilitate image processing, object detection, and other vision-related tasks using state-of-the-art algorithms and models.

## Features

- **Object Detection**: Utilize YOLOv8 (You Only Look Once) for real-time object detection in images and videos.
- **Image Utilities**: Access various utilities for image preprocessing, resizing, and manipulation using OpenCV.

## Installation

To use the Vision module, ensure that you have the required dependencies installed. You can find the installation instructions in the [Installation Guide](../installation.md).

## Usage

### Object Detection

The Vision module includes a detector that wraps the YOLOv8 model. Below is an example of how to use the detector:

```python
from Library.vision.detector import YOLODetector

# Initialize the detector
detector = YOLODetector()

# Perform detection on an image
results = detector.detect("path/to/image.jpg")

# Process results
for result in results:
    print(f"Detected {result['label']} with confidence {result['confidence']}")
```

### Image Utilities

The module also provides utility functions for image processing. Here’s an example of resizing an image:

```python
from Library.vision.utils import resize_image

# Resize an image
resized_image = resize_image("path/to/image.jpg", width=640, height=480)
```

## Classes and Methods

### YOLODetector

- **`__init__()`**: Initializes the YOLO detector.
- **`detect(image_path: str)`**: Performs object detection on the specified image and returns the detection results.

### Image Utilities

- **`resize_image(image_path: str, width: int, height: int)`**: Resizes the given image to the specified dimensions.

## Conclusion

The Vision module is a powerful tool for integrating computer vision capabilities into your applications. For more detailed information on the API and available methods, refer to the [API Reference](../api_reference.md).