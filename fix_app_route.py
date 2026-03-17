
import os

with open("backend/app.py", "r", encoding="utf-8") as f:
    text = f.read()

new_route = """@app.route("/")
def index():
    frontend_dir = os.path.join(os.path.dirname(__file__), "..", "frontend")
    return send_from_directory(frontend_dir, "index.html")

@app.route("/login")
def login_page():
    frontend_dir = os.path.join(os.path.dirname(__file__), "..", "frontend")
    return send_from_directory(frontend_dir, "auth.html")

"""

text = text.replace("""@app.route("/")\ndef index():\n    frontend_dir = os.path.join(os.path.dirname(__file__), "..", "frontend")\n    return send_from_directory(frontend_dir, "index.html")\n""", new_route)

with open("backend/app.py", "w", encoding="utf-8") as f:
    f.write(text)

