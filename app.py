import streamlit as st
from PIL import Image
from ocr_utils import extract_text_from_image
from ai_analyzer import (
    analyze_nutrition_with_ai, 
    get_meal_suggestions,
    get_health_comparison,
    get_structured_nutrition_data
)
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

# Page config
st.set_page_config(
    page_title="AI Nutrition Analyzer",
    page_icon="🍎",
    layout="wide"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 1rem 0;
    }
    .subtitle {
        text-align: center;
        color: #666;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .tech-badge {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        margin: 0.2rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
        padding: 0.75rem;
        border-radius: 10px;
        border: none;
        font-size: 1.1rem;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">🍎 AI-Powered Nutrition Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Upload a nutrition label and get intelligent AI analysis powered by LangChain + OpenAI GPT-3.5</div>', unsafe_allow_html=True)

# Technology badges
st.markdown("""
<div style='text-align: center; margin-bottom: 2rem;'>
    <span class='tech-badge'>🔗 LangChain</span>
    <span class='tech-badge'>🤖 OpenAI GPT-3.5</span>
    <span class='tech-badge'>🔍 Tesseract OCR</span>
    <span class='tech-badge'>⚡ Streamlit</span>
</div>
""", unsafe_allow_html=True)

# Sidebar for user profile (optional)
with st.sidebar:
    st.header("👤 User Profile (Optional)")
    st.write("Provide your details for personalized recommendations")
    
    age = st.number_input("Age", min_value=1, max_value=120, value=25, step=1)
    weight = st.number_input("Weight (kg)", min_value=1, max_value=300, value=70, step=1)
    
    goals = st.selectbox(
        "Health Goals",
        ["General Health", "Weight Loss", "Muscle Gain", "Heart Health", "Diabetes Management"]
    )
    
    conditions = st.multiselect(
        "Medical Conditions",
        ["None", "Diabetes", "Hypertension", "High Cholesterol", "Food Allergies", "Lactose Intolerance"]
    )
    
    restrictions = st.multiselect(
        "Dietary Restrictions",
        ["None", "Vegetarian", "Vegan", "Gluten-Free", "Keto", "Low-Carb", "Low-Fat"]
    )
    
    use_profile = st.checkbox("Use profile for personalized analysis", value=False)
    
    st.divider()
    
    # Product name input for comparison
    st.subheader("📦 Product Info (Optional)")
    product_name = st.text_input("Product Name", placeholder="e.g., Kellogg's Corn Flakes")
    
    st.divider()
    st.caption("💡 **Powered by LangChain**")
    st.caption("Using structured prompts and chains for intelligent AI analysis")

# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📤 Upload Nutrition Label")
    uploaded_file = st.file_uploader(
        "Choose an image of a nutrition label",
        type=["jpg", "png", "jpeg"],
        help="Upload a clear photo of the nutrition facts label"
    )
    
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=True)

with col2:
    if uploaded_file:
        st.subheader("🔍 Analysis Options")
        
        col_a, col_b = st.columns(2)
        
        with col_a:
            analyze_btn = st.button("🧠 AI Analysis", type="primary", use_container_width=True)
            meal_btn = st.button("🍽️ Meal Ideas", use_container_width=True)
        
        with col_b:
            compare_btn = st.button("⚖️ Compare", use_container_width=True)
            extract_btn = st.button("📊 Extract Data", use_container_width=True)

# Results section (full width)
if uploaded_file:
    
    # Extract text once and cache it
    if 'extracted_text' not in st.session_state or st.session_state.get('last_file') != uploaded_file.name:
        with st.spinner("🔄 Extracting text from image..."):
            st.session_state.extracted_text = extract_text_from_image(image)
            st.session_state.last_file = uploaded_file.name
    
    extracted_text = st.session_state.extracted_text
    
    # Validate nutrition label
    if not is_nutrition_label(extracted_text):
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
        
        with st.expander("🔍 Show extracted text (for debugging)"):
            st.text(extracted_text if extracted_text else "No text detected")
    
    else:
        st.success("✅ Nutrition label detected!")
        
        # Show extracted text
        with st.expander("📄 View Extracted Text"):
            st.text(extracted_text)
        
        # Prepare user profile if enabled
        user_profile = None
        if use_profile:
            user_profile = {
                'age': age,
                'weight': weight,
                'goals': goals,
                'conditions': ', '.join(conditions),
                'restrictions': ', '.join(restrictions)
            }
        
        st.divider()
        
        # AI Analysis
        if analyze_btn:
            with st.spinner("🤖 LangChain is processing your request..."):
                ai_analysis = analyze_nutrition_with_ai(extracted_text, user_profile)
            
            st.subheader("🧠 AI Analysis Results")
            st.markdown(ai_analysis)
            
            if user_profile:
                st.info("✨ This analysis is personalized based on your profile!")
        
        # Meal Suggestions
        if meal_btn:
            with st.spinner("👨‍🍳 AI is creating meal suggestions..."):
                meal_ideas = get_meal_suggestions(extracted_text)
            
            st.subheader("🍽️ AI Meal Suggestions")
            st.markdown(meal_ideas)
        
        # Health Comparison
        if compare_btn:
            if not product_name:
                st.warning("⚠️ Please enter a product name in the sidebar for comparison!")
            else:
                with st.spinner("⚖️ AI is comparing this product..."):
                    comparison = get_health_comparison(product_name, extracted_text)
                
                st.subheader(f"⚖️ Health Comparison: {product_name}")
                st.markdown(comparison)
        
        # Structured Data Extraction
        if extract_btn:
            with st.spinner("📊 Extracting structured nutrition data..."):
                structured_data = get_structured_nutrition_data(extracted_text)
            
            st.subheader("📊 Structured Nutrition Data")
            
            if "error" in structured_data:
                st.error(structured_data["error"])
            else:
                # Display in a nice table format
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Calories", structured_data.get('calories', 'N/A'))
                    st.metric("Protein", f"{structured_data.get('protein', 'N/A')} g")
                    st.metric("Fiber", f"{structured_data.get('fiber', 'N/A')} g")
                
                with col2:
                    st.metric("Total Fat", f"{structured_data.get('total_fat', 'N/A')} g")
                    st.metric("Carbs", f"{structured_data.get('carbohydrates', 'N/A')} g")
                    st.metric("Sodium", f"{structured_data.get('sodium', 'N/A')} mg")
                
                with col3:
                    st.metric("Saturated Fat", f"{structured_data.get('saturated_fat', 'N/A')} g")
                    st.metric("Sugar", f"{structured_data.get('sugar', 'N/A')} g")
                    st.metric("Serving Size", structured_data.get('serving_size', 'N/A'))
                
                st.info("📝 **Note:** This data was extracted using LangChain's structured output parser")

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #666; padding: 1rem;'>
    <p><strong>🔗 Powered by LangChain + OpenAI GPT-3.5</strong> | 🔬 OCR by Tesseract</p>
    <p style='font-size: 0.9rem;'>This project demonstrates LangChain's capabilities for structured AI workflows</p>
    <p style='font-size: 0.85rem; color: #999;'>Features: Prompt Templates • LLM Chains • Output Parsers • Structured Data Extraction</p>
</div>
""", unsafe_allow_html=True)
