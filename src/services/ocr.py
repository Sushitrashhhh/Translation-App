import numpy as np
import easyocr
from PIL import Image
import streamlit as st


@st.cache_resource

def get_reader(lang_code):
    return easyocr.Reader([lang_code,'en'], gpu=False)

def extract_text_from_image(image_file, lang_code='en'):
    try:
        img = Image.open(image_file)
        img_array = np.array(img)

        reader = get_reader(lang_code)
        result = reader.readtext(img_array, detail=0, paragraph=True)

        full_text = " ".join(result)

        if not full_text:
            return "error: No text found in the image."
        return full_text
    
    except Exception as e:
        return f"error: {str(e)}"