# from langchain_core.prompts import PromptTemplate
# from langchain_openai import OpenAI
#
# def analyze_nutrition(label_text):
#     prompt = PromptTemplate(
#         input_variables=["label"],
#         template="""
# You are a nutrition expert.
#
# Extract calories and nutrients from this label text.
# Then explain it in simple language.
#
# Label Text:
# {label}
#
# Return output in this format:
# Calories:
# Protein:
# Carbohydrates:
# Sugar:
# Fat:
# Explanation:
# """
#     )
#
#     # 🔑 ADD API KEY DIRECTLY HERE
#     llm = OpenAI(
#         temperature=0,
#         api_key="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"
#     )
#
#     return llm.invoke(prompt.format(label=label_text))
#
#
#
from openai import OpenAI
import base64

client = OpenAI()

def generate_nutrition_image(text, output_file="nutrition_report.png"):
    prompt = f"""
Create a clean nutrition report image.
White background, modern card style.
Clear headings and readable font.

Content:
{text}
"""

    result = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024"
    )

    image_base64 = result.data[0].b64_json
    image_bytes = base64.b64decode(image_base64)

    with open(output_file, "wb") as f:
        f.write(image_bytes)

    print(f"✅ Image saved as {output_file}")
