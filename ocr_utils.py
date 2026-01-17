#
# from PIL import Image, ImageEnhance, ImageFilter
# import pytesseract
#
# # Set tesseract path (Windows)
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
#
# def extract_text_from_image(image):
#     # Convert to grayscale
#     image = image.convert("L")
#
#     # Increase contrast
#     enhancer = ImageEnhance.Contrast(image)
#     image = enhancer.enhance(2)
#
#     # Sharpen image
#     image = image.filter(ImageFilter.SHARPEN)
#
#     # OCR config for better accuracy
#     custom_config = r'--oem 3 --psm 6'
#
#     text = pytesseract.image_to_string(image, config=custom_config)
#     return text.strip()


from PIL import Image, ImageEnhance, ImageFilter
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_image(image):
    image = image.convert("L")
    image = ImageEnhance.Contrast(image).enhance(2)
    image = image.filter(ImageFilter.SHARPEN)
    return pytesseract.image_to_string(image)
