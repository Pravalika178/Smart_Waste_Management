import streamlit as st
from PIL import Image
import random
import os

class_names = ['plastic', 'organic', 'recyclable', 'hazardous']

def mock_predict_image(img_path):
    label = random.choice(class_names)
    confidence = random.uniform(0.5, 1.0)
    return label, confidence

st.title("AI-Based Waste Classifier")

uploaded = st.file_uploader("Upload a waste image", type=['jpg', 'jpeg', 'png'])

if uploaded:
    with open("temp.jpg", "wb") as f:
        f.write(uploaded.read())
    
    st.image("temp.jpg", caption="Uploaded Image", use_column_width=True)

    label, confidence = mock_predict_image("temp.jpg")
    st.success(f"Predicted Category: {label} ({confidence:.2%} confidence)")

    os.remove("temp.jpg")
