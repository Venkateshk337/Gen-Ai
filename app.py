# import streamlit as st
# from PIL import Image
# from ocr_utils import extract_text_from_image
# from llm_utils import analyze_nutrition
#
# st.set_page_config(page_title="AI Calorie Label Reader", layout="centered")
#
# st.title("📦 Smart AI Calorie Tracker (Label Image)")
# st.write("Upload the **backside nutrition label image** of a food product")
#
# uploaded_file = st.file_uploader(
#     "Upload Nutrition Label Image",
#     type=["png", "jpg", "jpeg"]
# )
#
# if uploaded_file:
#     image = Image.open(uploaded_file)
#
#     st.image(image, caption="Uploaded Label Image", use_column_width=True)
#
#     if st.button("🔍 Analyze Nutrition"):
#         with st.spinner("Reading label & analyzing..."):
#             label_text = extract_text_from_image(image)
#
#             if not label_text:
#                 st.error("Could not read text from image")
#             else:
#                 st.subheader("📄 Extracted Text")
#                 st.text(label_text)
#
#                 result = analyze_nutrition(label_text)
#
#                 st.subheader("🧠 AI Nutrition Analysis")
#                 st.write(result)
#


import streamlit as st
from PIL import Image
from ocr_utils import extract_text_from_image
from nutrition_analyzer import analyze_nutrition
import re

def is_nutrition_label(text):
    """Check if the extracted text contains nutrition/supplement label keywords"""
    if not text or len(text.strip()) < 10:
        return False
    
    # Keywords that indicate a nutrition or supplement label
    nutrition_keywords = [
        r'nutrition\s+facts',
        r'supplement\s+facts',
        r'calories?',
        r'serving\s+size',
        r'total\s+fat',
        r'carbohydrate',
        r'protein',
        r'vitamin',
        r'daily\s+value',
        r'amount\s+per\s+serving',
        r'% dv',
        r'ingredients'
    ]
    
    text_lower = text.lower()
    
    # Check if at least 2 keywords are present
    matches = sum(1 for keyword in nutrition_keywords if re.search(keyword, text_lower))
    
    return matches >= 2

st.title("📦 Smart AI Calorie Tracker (No API)")
st.write("Upload a photo of a **Nutrition Facts** or **Supplement Facts** label")

file = st.file_uploader("Upload nutrition label image", ["jpg","png","jpeg"])

if file:
    img = Image.open(file)
    st.image(img, width='stretch')

    if st.button("Analyze"):
        with st.spinner("Extracting text from image..."):
            text = extract_text_from_image(img)
        
        # Validate if it's a nutrition label
        if not is_nutrition_label(text):
            st.error("⚠️ **This doesn't appear to be a nutrition label!**")
            st.warning("""
            Please upload a clear photo of:
            - **Nutrition Facts** label (from food products)
            - **Supplement Facts** label (from vitamins/supplements)
            
            Make sure the label is:
            ✓ Well-lit and in focus
            ✓ Clearly visible without glare
            ✓ Oriented correctly (not upside down)
            """)
            
            # Still show extracted text for debugging
            with st.expander("🔍 Show extracted text (for debugging)"):
                st.text(text if text else "No text detected")
        else:
            st.success("✅ Nutrition label detected!")
            
            st.subheader("📄 Extracted Text")
            st.text(text)

            result = analyze_nutrition(text)
            st.subheader("📊 Nutrition Analysis")
            st.write(result)
