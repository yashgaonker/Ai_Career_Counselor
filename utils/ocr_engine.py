from email.mime import image
import tensorflow as tf
import numpy as np
import cv2
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "ocr_model.h5")

model = None


def load_model_once():
    global model
    if model is None:
        model = tf.keras.models.load_model(MODEL_PATH, complie=False)
    return model


def preprocess_image(image_path):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    img = cv2.resize(img, (128, 32))
    img = img / 255.0
    img = np.expand_dims(img, axis=-1)
    img = np.expand_dims(img, axis=0)
    return img


def predict_text(image_path):
    model = load_model_once()
    prediction = model.predict(image)
    return prediction


def decode_prediction(prediction):
    # Placeholder — depends on your model output
    return "Sample extracted text"
