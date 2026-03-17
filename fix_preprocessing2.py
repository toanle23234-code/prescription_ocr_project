
# -*- coding: utf-8 -*-
import os
import re

with open("ocr/ocr_engine.py", "r", encoding="utf-8") as f:
    text = f.read()

new_func = """def preprocess_image(img):
    # Chuyen sang grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Phong to anh 2x-3x de Tesseract doc ro hon
    h, w = gray.shape
    scale = max(1, 2000 // max(h, w))
    if scale > 1:
        gray = cv2.resize(gray, (w * scale, h * scale), interpolation=cv2.INTER_CUBIC)

    # Kh? nhieu nhe, giup xoa hat bui ma khong lam mat dau cau
    gray = cv2.GaussianBlur(gray, (3, 3), 0)

    # Tang do tuong phan CLAHE (Sieu tot cho Tesseract LSTM)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    gray = clahe.apply(gray)
    
    # Lam net chu, khong dung Threshold vi no gay dut net
    sharpen_kernel = np.array([[0, -1, 0],
                               [-1, 5, -1],
                               [0, -1, 0]])
    gray = cv2.filter2D(gray, -1, sharpen_kernel)

    # Ch?nh nghieng
    gray = deskew(gray)
    
    return gray
"""

text = re.sub(r"def preprocess_image\(img\):.*?return gray\n", new_func, text, flags=re.DOTALL)

# Update config to PSM 6 hoac 3
text = text.replace("r\"--oem 1 --psm 4\"", "r\"--oem 1 --psm 6\"")

with open("ocr/ocr_engine.py", "w", encoding="utf-8") as f:
    f.write(text)
print("Updated successfully")

