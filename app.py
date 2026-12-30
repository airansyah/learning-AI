from pathlib import Path

import numpy as np
import streamlit as st
from PIL import Image, ImageOps  # 1. Added ImageOps

MODEL_PATH = Path(__file__).parent / "model.keras"
CLASS_NAMES = [
    "T-shirt/top", "Trouser", "Pullover", "Dress", "Coat",
    "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"
]

@st.cache_resource
def load_model():
    import tensorflow as tf
    return tf.keras.models.load_model(MODEL_PATH)

def prepare(image, invert):
    image = ImageOps.exif_transpose(image).convert("L")
    if invert:
        image = ImageOps.invert(image)

    # 2. Replaced resize() with ImageOps.pad() so color=0 works and aspect ratio is preserved
    image = ImageOps.pad(image, (28, 28), color=0)
    return np.array(image, dtype="float32").reshape(1, 28, 28, 1) / 255.0

st.title("Clothes Classifier")
if not MODEL_PATH.exists():
    st.error("model.keras not found. Please run `python train.py` first.")
    st.stop()

file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
invert = st.checkbox("Invert colors", value=False)

if file:
    image = Image.open(file)
    st.image(image, width=200)

    probs = load_model().predict(prepare(image, invert), verbose=0)[0]
    best = int(np.argmax(probs))
    st.success(f"Predicted class: {CLASS_NAMES[best]} ({probs[best]*100:.2f}%)")

    # 3. Passed the class names and probabilities to the bar chart
    st.bar_chart(dict(zip(CLASS_NAMES, probs)), horizontal=True)