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

st.title("📦 Smart AI Calorie Tracker (No API)")

file = st.file_uploader("Upload nutrition label image", ["jpg","png","jpeg"])

if file:
    img = Image.open(file)
    st.image(img, use_container_width=True)

    if st.button("Analyze"):
        text = extract_text_from_image(img)
        st.subheader("Extracted Text")
        st.text(text)

        result = analyze_nutrition(text)
        st.subheader("Nutrition Result")
        st.write(result)
