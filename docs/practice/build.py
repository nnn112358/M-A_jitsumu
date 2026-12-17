"""questions.js を template.html に埋め込んで、1ファイルで開ける index.html を作る。"""
from pathlib import Path
here = Path(__file__).parent
tpl = (here / "template.html").read_text(encoding="utf-8")
js = (here / "questions.js").read_text(encoding="utf-8")
assert "/*__QUESTIONS__*/" in tpl
(here / "index.html").write_text(tpl.replace("/*__QUESTIONS__*/", js), encoding="utf-8")
print("wrote index.html")
