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

def extract_per_100g_column(text):
    lines = [l.strip().lower() for l in text.splitlines() if l.strip()]

    # Find "per 100g"
    try:
        idx = lines.index("per 100g")
    except ValueError:
        return {}

    values = []
    for l in lines[idx + 1:]:
        num = clean_num(l)
        if num is not None:
            values.append(num)
        if len(values) >= len(NUTRIENTS_ORDER):
            break

    return dict(zip(NUTRIENTS_ORDER, values))

def classify(v, low, high):
    if v is None:
        return "Unknown"
    if v <= low:
        return "Low"
    elif v <= high:
        return "Moderate"
    return "High"

def analyze_nutrition(text):
    data = extract_per_100g_column(text)

    kcal = data.get("energy_kcal")
    fat = data.get("fat")
    sugar = data.get("sugars")
    carbs = data.get("carbohydrate")
    fibre = data.get("fibre")
    protein = data.get("protein")
    salt = data.get("salt")

    return f"""
🔍 Nutrition Analysis (Per 100g)

Calories: {kcal} kcal ({classify(kcal,100,300)})
Carbohydrates: {carbs} g
Sugar: {sugar} g ({classify(sugar,5,22)})
Fat: {fat} g ({classify(fat,3,17)})
Fibre: {fibre} g
Protein: {protein} g
Salt: {salt} g

🧠 Health Insight:
• Sugar {"High – limit intake" if sugar and sugar > 22 else "Acceptable"}
• Fat {"Moderate" if fat and fat < 17 else "High"}
• Fibre {"High – good for digestion" if fibre and fibre > 5 else "Low fibre"}
• Protein {"Low – not a protein source" if protein and protein < 5 else "Adequate"}

📌 Recommendation:
{"Occasional consumption only" if sugar and sugar > 22 else "Safe in moderation"}
"""



