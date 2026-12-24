"""Refresh the offline copy of editor.html inside index.html."""
from pathlib import Path
import base64
import re

root = Path(__file__).resolve().parent
page = root / "index.html"
source = base64.b64encode((root / "editor.html").read_bytes()).decode()
html, count = re.subn(r'(id="shapeSource"[^>]*>)[^<]+', lambda match: match[1] + source, page.read_text(encoding="utf-8"))
if count != 1:
    raise ValueError("Expected one embedded editor")
page.write_text(html, encoding="utf-8")
