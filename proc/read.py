import pytesseract
from PIL import Image
from io.clickPic import capture_image
import os
import json

# sudo apt install tesseract-ocr tesseract-ocr-eng

with open("../config.json", "r") as f:
    OCR_LANG = json.load(f)["OCR_LANG"]

def extract_text(image_path, lang="eng"):
    try:
        img = Image.open(image_path)
        raw_text = pytesseract.image_to_string(img, lang=lang)
        cleaned = raw_text.strip().replace("\n\n", "\n")
        return cleaned
    except Exception as e:
        print(f"[ERROR] OCR failed: {e}")
        return "" 


def read_scene(lang=OCR_LANG):

    print("[INFO] Started reading...")

    image_path = capture_image()

    print("[INFO] Running OCR...")
    text = extract_text(image_path, lang=lang)

    if not text:
        print("[WARN] No readable text detected.")
    else:
        print(f"[INFO] OCR Extraction Complete. Text length: {len(text)} characters")

    os.remove(image_path)
    return text


if __name__ == "__main__":
    # comment out clickpic import 
    detected_text = extract_text("/home/snom/Downloads/screen.jpg",lang="eng")
    print("\n[EXTRACTED TEXT]:\n", detected_text)
