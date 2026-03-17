
import os
import shutil

filepath = "frontend/index.html"
shutil.copy(filepath, filepath + ".bak")

with open(filepath, "r", encoding="utf-8") as f:
    text = f.read()

try:
    fixed_text = text.encode("windows-1252").decode("utf-8")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(fixed_text)
    print("SUCCESS: Decoded using windows-1252 -> utf-8")
except Exception as e:
    print(f"Failed to fix: {e}")

