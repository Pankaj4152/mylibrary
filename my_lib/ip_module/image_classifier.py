from tensorflow.keras.applications.vgg16 import VGG16, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image
import numpy as np
def predict_image(image_path):
# 1. Load the pre-trained VGG16 model with ImageNet weights
  model = VGG16(weights='imagenet')

# 2. Load your image and resize it to 224x224 pixels (required by VGG16)
    # Change this to your image file path
  img = image.load_img(image_path, target_size=(224, 224))

# 3. Convert the image to a numpy array
  x = image.img_to_array(img)

# 4. Expand dimensions to match the model's input shape (1, 224, 224, 3)
  x = np.expand_dims(x, axis=0)

# 5. Preprocess the image for VGG16
  x = preprocess_input(x)

# 6. Predict the class probabilities
  preds = model.predict(x)

# 7. Decode and print the top 3 predictions with class names and probabilities
  return decode_predictions(preds, top=3)[0]
