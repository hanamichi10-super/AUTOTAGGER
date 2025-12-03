from PIL import Image

def extract_text_from_image(img_path):
    """
    Placeholder OCR. Returns simple info.
    Real OCR (pytesseract) does not support Python 3.14 yet.
    """
    try:
        img = Image.open(img_path)
        w, h = img.size
        return f"Image with size {w}x{h}, colors appear dominant."
    except:
        return "Image content description unavailable."
