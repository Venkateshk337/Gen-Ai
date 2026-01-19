"""
AI-Powered Nutrition Analyzer using LangChain + OpenAI GPT
Simplified version using direct LangChain-OpenAI integration
"""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Initialize LangChain OpenAI LLM
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.7,
    openai_api_key=os.getenv("OPENAI_API_KEY")
)

# Output parser
output_parser = StrOutputParser()

def analyze_nutrition_with_ai(extracted_text, user_profile=None):
    """
    Use LangChain + OpenAI GPT to analyze nutrition label text
    
    Args:
        extracted_text: OCR extracted text from nutrition label
        user_profile: Optional dict with user info (age, weight, goals, conditions)
    
    Returns:
        AI-generated nutrition analysis and recommendations
    """
    
    # Build the base prompt template
    if user_profile:
        template = """You are an expert nutritionist and dietitian. Analyze the following nutrition label text and provide:

1. **Extracted Nutrition Facts** (in a clean, structured format)
   - Calories
   - Total Fat
   - Saturated Fat
   - Carbohydrates
   - Sugar
   - Fiber
   - Protein
   - Sodium/Salt
   - Any vitamins or minerals

2. **Health Classification**
   - Classify each nutrient as Low/Moderate/High based on standard dietary guidelines
   - Consider per-serving values

3. **Health Insights**
   - Is this product healthy or unhealthy?
   - What are the main concerns (if any)?
   - What are the benefits (if any)?

4. **PERSONALIZED Recommendations** based on user profile:
   - Age: {age}
   - Weight: {weight} kg
   - Health Goals: {goals}
   - Medical Conditions: {conditions}
   - Dietary Restrictions: {restrictions}

Focus on how this product fits their specific health goals and conditions.

Nutrition Label Text:
{label_text}
"""
        
        prompt = ChatPromptTemplate.from_template(template)
        chain = prompt | llm | output_parser
        
        try:
            result = chain.invoke({
                "label_text": extracted_text,
                "age": user_profile.get('age', 'Not specified'),
                "weight": user_profile.get('weight', 'Not specified'),
                "goals": user_profile.get('goals', 'General health'),
                "conditions": user_profile.get('conditions', 'None'),
                "restrictions": user_profile.get('restrictions', 'None')
            })
            
            return result
        
        except Exception as e:
            return f"❌ Error analyzing with AI: {str(e)}\n\nPlease check your API key and internet connection."
    
    else:
        # No user profile - use base template
        template = """You are an expert nutritionist and dietitian. Analyze the following nutrition label text and provide:

1. **Extracted Nutrition Facts** (in a clean, structured format)
   - Calories
   - Total Fat
   - Saturated Fat
   - Carbohydrates
   - Sugar
   - Fiber
   - Protein
   - Sodium/Salt
   - Any vitamins or minerals

2. **Health Classification**
   - Classify each nutrient as Low/Moderate/High based on standard dietary guidelines
   - Consider per-serving values

3. **Health Insights**
   - Is this product healthy or unhealthy?
   - What are the main concerns (if any)?
   - What are the benefits (if any)?

4. **Recommendations**
   - Who should consume this product?
   - Who should avoid it?
   - Suggested serving size and frequency

Nutrition Label Text:
{label_text}
"""
        
        prompt = ChatPromptTemplate.from_template(template)
        chain = prompt | llm | output_parser
        
        try:
            result = chain.invoke({"label_text": extracted_text})
            return result
        
        except Exception as e:
            return f"❌ Error analyzing with AI: {str(e)}\n\nPlease check your API key and internet connection."


def get_meal_suggestions(nutrition_data):
    """
    Get AI-powered meal suggestions using LangChain
    """
    
    template = """You are a creative nutritionist and meal planner.

Based on this nutrition information, suggest 3 healthy meal ideas that incorporate this product:

{nutrition_data}

For each meal suggestion, provide:
- 🍽️ Meal name
- 📝 Brief description (2-3 sentences)
- ✅ Why it's a good pairing
- 🔢 Estimated total calories

Keep suggestions practical, easy to prepare, and delicious!

Format your response with clear headings and emojis for better readability."""
    
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | llm | output_parser
    
    try:
        result = chain.invoke({"nutrition_data": nutrition_data})
        return result
    
    except Exception as e:
        return f"❌ Error getting meal suggestions: {str(e)}"


def get_health_comparison(product_name, nutrition_data):
    """
    Compare product with similar alternatives using LangChain
    """
    
    template = """You are a nutrition expert helping consumers make informed choices.

Product: {product_name}

Nutrition Data:
{nutrition_data}

Please provide:
1. **Health Rating** (1-10 scale with explanation)
2. **Comparison with similar products** (general market comparison)
3. **Healthier alternatives** (suggest 2-3 similar but healthier options)
4. **Key concerns** (what to watch out for)
5. **Best use cases** (when this product is appropriate)

Be honest, balanced, and helpful in your assessment."""
    
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | llm | output_parser
    
    try:
        result = chain.invoke({
            "product_name": product_name,
            "nutrition_data": nutrition_data
        })
        return result
    
    except Exception as e:
        return f"❌ Error getting comparison: {str(e)}"


def get_structured_nutrition_data(extracted_text):
    """
    Extract structured nutrition data using LangChain
    """
    
    template = """Extract the nutrition information from this label text and format it as a simple key-value list.

Label Text:
{label_text}

Return ONLY the following information (use "N/A" if not found):
- Calories: [number]
- Total Fat: [number] g
- Saturated Fat: [number] g
- Carbohydrates: [number] g
- Sugar: [number] g
- Fiber: [number] g
- Protein: [number] g
- Sodium: [number] mg
- Serving Size: [description]

Be precise and extract only the numbers."""
    
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | llm | output_parser
    
    try:
        result = chain.invoke({"label_text": extracted_text})
        
        # Parse the result into a dict
        data = {}
        for line in result.split('\n'):
            if ':' in line:
                key, value = line.split(':', 1)
                key = key.strip('- ').strip().lower().replace(' ', '_')
                value = value.strip()
                data[key] = value
        
        return data
    
    except Exception as e:
        return {"error": f"Could not parse nutrition data: {str(e)}"}
