
import os
import re

with open("ocr/ocr_engine.py", "r", encoding="utf-8") as f:
    text = f.read()

new_func = """def preprocess_image(img):
    # Chuy?n sang grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Phóng to ?nh 2x-3x d? Tesseract d?c rõ hon (t?i thi?u 300 DPI)
    # Tesseract LSTM ho?t d?ng t?t nh?t ? c? ch? chi?u cao 30-33 pixel
    h, w = gray.shape
    scale = max(1, 2000 // max(h, w))
    if scale > 1:
        gray = cv2.resize(gray, (w * scale, h * scale), interpolation=cv2.INTER_CUBIC)

    # Kh? nhi?u nh?
    gray = cv2.blur(gray, (3, 3))

    # Tesseract 4/5 (LSTM) thích ?nh grayscale có d? tuong ph?n t?t HON LÀ ?nh nh? phân den tr?ng hoàn toàn.
    # Nên ta dùng CLAHE d? tang d? nh?y sáng thay vì binarize (Threshold) làm d?t gãy nét ch? và d?u câu.
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    gray = clahe.apply(gray)
    
    # Làm nét ch?
    sharpen_kernel = np.array([[0, -1, 0],
                               [-1, 5, -1],
                               [0, -1, 0]])
    gray = cv2.filter2D(gray, -1, sharpen_kernel)

    # Ch?nh nghiêng
    gray = deskew(gray)
    
    # Không dùng Morphology (Open/Close) vì nó hay xóa m?t d?u câu ti?ng Vi?t nh? nhu ., ?, ~

    return gray
"""

text = re.sub(r"def preprocess_image\(img\):.*?return gray\n", new_func, text, flags=re.DOTALL)

# Update config to PSM 6/3
text = text.replace("config = r\"--oem 1 --psm 4\"", "config = r\"--oem 1 --psm 6\"")

with open("ocr/ocr_engine.py", "w", encoding="utf-8") as f:
    f.write(text)
print("Updated successfully")

