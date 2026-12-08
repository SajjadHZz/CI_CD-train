from pathlib import Path
from app import add

Path("site").mkdir(exist_ok=True)
Path("site/index.html").write_text(f"<h1>2 + 3 = {add(2, 3)}</h1>")