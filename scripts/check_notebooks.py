"""從 repo 根目錄執行，結果只留在記憶體。"""
from pathlib import Path
from tempfile import TemporaryDirectory

import nbformat
from nbclient import NotebookClient

paths = sorted(Path("notebooks").glob("*.ipynb"))
if not paths:
    raise SystemExit("找不到 Notebook")
for path in paths:
    book = nbformat.read(path, as_version=4)
    nbformat.validate(book)
    code = [cell for cell in book.cells if cell.cell_type == "code"]
    if path.name.startswith(("Ch01_", "Ch02_", "Ch03_")):
        print("略過整份（需 Gemini 或互動輸入）", path.name)
        continue
    if not code:
        raise ValueError(f"{path} 沒有程式碼")
    with TemporaryDirectory() as cwd:
        NotebookClient(book, kernel_name="python3", timeout=90).execute(cwd=cwd)
    print("通過", path.name, flush=True)
