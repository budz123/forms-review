"""Flask dashboard and portable HTML export."""
from pathlib import Path
import json
import sys
from flask import Flask, Response

app = Flask(__name__)
ROOT = Path(__file__).resolve().parent

def page():
    data = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    html = (ROOT / "view.html").read_text(encoding="utf-8")
    return html.replace("__DATA__", json.dumps(data).replace("<", r"\u003c"))

@app.get("/")
def index():
    return Response(page(), mimetype="text/html")

if __name__ == "__main__":
    if "--build" in sys.argv:
        (ROOT / "index.html").write_text(page(), encoding="utf-8")
    else:
        app.run(host="127.0.0.1", port=5000)
