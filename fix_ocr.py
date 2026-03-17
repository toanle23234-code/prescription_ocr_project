
import re
with open("ocr/ocr_engine.py", "r", encoding="utf-8") as f:
    text = f.read()

new_func = """def extract_text(image_path):
    # Dùng numpy d? d?c file, tránh l?i du?ng d?n có ký t? Unicode
    img_array = np.fromfile(image_path, dtype=np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    if img is None:
        return "Không th? d?c ?nh. Ki?m tra l?i du?ng d?n file."

    processed = preprocess_image(img)

    try:
        # C?u hình Tesseract: OEM 1 = LSTM (neural net), PSM 4 = c?t van b?n
        config = r"--oem 1 --psm 4"
        text = pytesseract.image_to_string(processed, lang="vie+eng", config=config)
        return text
    except pytesseract.TesseractNotFoundError:
        return "L?I CHUA CÀI Ð?T: Máy tính c?a b?n chua du?c cài d?t ph?n m?m Tesseract OCR! Vui lòng cài ph?n m?m theo hu?ng d?n d? AI có th? d?c du?c ch?."
    except Exception as e:
        return f"Ðã x?y ra l?i trong quá trình d?c ?nh: {str(e)}"
"""

text = re.sub(r"def extract_text\(image_path\):.*?(?=\n\n\nif __name__ ==)", new_func, text, flags=re.DOTALL)

with open("ocr/ocr_engine.py", "w", encoding="utf-8") as f:
    f.write(text)

