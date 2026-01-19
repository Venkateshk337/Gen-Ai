# # import re
# #
# # def clean_num(s):
# #     if not s:
# #         return None
# #     s = s.replace(",", ".")
# #     s = re.sub(r"[^0-9.]", "", s)
# #     try:
# #         return float(s)
# #     except:
# #         return None
# #
# # def find(label, text):
# #     match = re.search(rf"{label}.*?(\d+[.,]?\d*)", text, re.I | re.S)
# #     return clean_num(match.group(1)) if match else None
# #
# # def classify(value, low, high):
# #     if value is None:
# #         return "Unknown"
# #     if value <= low:
# #         return "Low"
# #     if value <= high:
# #         return "Moderate"
# #     return "High"
# #
# # def analyze_nutrition(text):
# #     calories = find("energy kcal", text)
# #     fat = find("fat", text)
# #     sugar = find("sugars?", text)
# #     carbs = find("carbohydrate", text)
# #     fibre = find("fibre", text)
# #     protein = find("protein", text)
# #     salt = find("salt", text)
# #
# #     sugar_lvl = classify(sugar, 5, 22)
# #     fat_lvl = classify(fat, 3, 17)
# #     cal_lvl = classify(calories, 100, 300)
# #
# #     return f"""
# # 🔍 Nutrition Analysis (Per 100g)
# #
# # Calories: {calories} kcal ({cal_lvl})
# # Carbohydrates: {carbs} g
# # Sugar: {sugar} g ({sugar_lvl})
# # Fat: {fat} g ({fat_lvl})
# # Fibre: {fibre} g
# # Protein: {protein} g
# # Salt: {salt} g
# #
# # 🧠 Health Insight:
# # • Sugar: {sugar_lvl} → {"Diabetic-friendly" if sugar_lvl=="Low" else "Limit intake"}
# # • Fat: {fat_lvl} → {"Balanced" if fat_lvl!="High" else "Avoid frequent use"}
# # • Fibre: {"Good for digestion" if fibre and fibre>5 else "Low fibre"}
# # • Protein: {"Low – not a protein source" if protein and protein<5 else "Adequate"}
# #
# # 📌 Recommendation:
# # {"Good for regular consumption" if sugar_lvl=="Low" else "Occasional consumption only"}
# # """
#
#
#
import re

NUTRIENTS_ORDER = [
    "energy_kj",
    "energy_kcal",
    "fat",
    "saturates",
    "carbohydrate",
    "sugars",
    "fibre",
    "protein",
    "salt"
]

def clean_num(val):
    if not val:
        return None
    val = val.replace(",", ".")
    val = re.sub(r"[^0-9.]", "", val)
    try:
        return float(val)
    except:
        return None

def extract_nutrition_values(text):
    """Extract nutrition values from any format (per 100g or per serving)"""
    
    def find_value(pattern, text):
        """Find a value using regex pattern"""
        match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
        if match:
            return clean_num(match.group(1))
        return None
    
    # Try to extract values using flexible patterns
    calories = find_value(r'calories?\s*(\d+)', text)
    
    # Total Fat (look for "Total Fat" or just "Fat")
    fat = find_value(r'total\s+fat\s*(\d+\.?\d*)\s*g', text)
    if not fat:
        fat = find_value(r'(?:^|\n)fat\s*(\d+\.?\d*)\s*g', text)
    
    # Carbohydrates
    carbs = find_value(r'total\s+carbohydrate\s*(\d+\.?\d*)\s*g', text)
    if not carbs:
        carbs = find_value(r'carbohydrate\s*(\d+\.?\d*)\s*g', text)
    
    # Sugar
    sugar = find_value(r'total\s+sugars?\s*(\d+\.?\d*)\s*g', text)
    if not sugar:
        sugar = find_value(r'sugars?\s*(\d+\.?\d*)\s*g', text)
    
    # Fiber
    fibre = find_value(r'dietary\s+fib(?:er|re)\s*(\d+\.?\d*)\s*g', text)
    if not fibre:
        fibre = find_value(r'fib(?:er|re)\s*(\d+\.?\d*)\s*g', text)
    
    # Protein
    protein = find_value(r'protein\s*(\d+\.?\d*)\s*g', text)
    
    # Salt/Sodium (convert sodium to salt if needed)
    salt = find_value(r'salt\s*(\d+\.?\d*)\s*g', text)
    if not salt:
        sodium_mg = find_value(r'sodium\s*(\d+\.?\d*)\s*mg', text)
        if sodium_mg:
            # Convert sodium (mg) to salt (g): salt = sodium × 2.5 / 1000
            salt = round(sodium_mg * 2.5 / 1000, 2)
    
    return {
        "calories": calories,
        "fat": fat,
        "carbs": carbs,
        "sugar": sugar,
        "fibre": fibre,
        "protein": protein,
        "salt": salt
    }

def classify(v, low, high):
    if v is None:
        return "Unknown"
    if v <= low:
        return "Low"
    elif v <= high:
        return "Moderate"
    return "High"

def analyze_nutrition(text):
    data = extract_nutrition_values(text)

    kcal = data.get("calories")
    fat = data.get("fat")
    sugar = data.get("sugar")
    carbs = data.get("carbs")
    fibre = data.get("fibre")
    protein = data.get("protein")
    salt = data.get("salt")

    return f"""
🔍 Nutrition Analysis (Per Serving)

Calories: {kcal if kcal else 'N/A'} kcal ({classify(kcal,100,300)})
Carbohydrates: {carbs if carbs else 'N/A'} g
Sugar: {sugar if sugar else 'N/A'} g ({classify(sugar,5,22)})
Fat: {fat if fat else 'N/A'} g ({classify(fat,3,17)})
Fibre: {fibre if fibre else 'N/A'} g
Protein: {protein if protein else 'N/A'} g
Salt: {salt if salt else 'N/A'} g

🧠 Health Insight:
{f"• Sugar: {'High – limit intake' if sugar > 22 else 'Moderate' if sugar > 5 else 'Low'}" if sugar else "• Sugar: Not listed"}
{f"• Fat: {'High' if fat > 17 else 'Moderate' if fat > 3 else 'Low'}" if fat else "• Fat: Not listed"}
{f"• Fibre: {'High – good for digestion' if fibre > 5 else 'Moderate' if fibre > 2 else 'Low'}" if fibre else "• Fibre: Not listed"}
{f"• Protein: {'High' if protein > 10 else 'Adequate' if protein >= 5 else 'Low – not a protein source'}" if protein else "• Protein: Not listed"}

📌 Recommendation:
{"Occasional consumption only – high sugar content" if sugar and sugar > 22 else "Safe in moderation" if kcal and kcal < 300 else "Monitor portion sizes"}
"""



