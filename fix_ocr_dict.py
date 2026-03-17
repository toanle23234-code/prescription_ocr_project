
# -*- coding: utf-8 -*-
with open("ocr/ocr_engine.py", "r", encoding="utf-8") as f:
    text = f.read()

import re
text = re.sub(r"replacements = \{.*?\}", """replacements = {
            "": "", "": "", "": "-", "|": "", "_": "", "[": "", "]": "",
            "l?n/ng?y": "l?n/ngày", "v?ên": "viên", "tuíp": "tuýp",
            "  ": " "
        }""", text, flags=re.DOTALL)

with open("ocr/ocr_engine.py", "w", encoding="utf-8") as f:
    f.write(text)

