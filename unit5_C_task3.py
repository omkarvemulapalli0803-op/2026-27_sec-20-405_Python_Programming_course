import importlib
from pathlib import Path

files = {
    "mypkg/__init__.py": "from .math_utils import add\nfrom .text_utils import shout\n",
    "mypkg/math_utils.py": "def add(a, b):\n    return a + b\n",
    "mypkg/text_utils.py": "def shout(s):\n    return s.upper() + '!'\n",
}

for path, code in files.items():
    p = Path(path)
    p.parent.mkdir(exist_ok=True)
    p.write_text(code)

importlib.invalidate_caches()
import mypkg

print(mypkg.add(2, 3))     # 5
print(mypkg.shout("hi"))   # HI!