"""Check course navigation, shared assets and the offline local-model example."""
import ast
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit

from lessons import LESSONS

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "downloads"))
from club_guide import guide, recorded_reply


class Links(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.source = source
        self.feed(source.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        params = dict(attrs)
        for key in ("src", "href"):
            if key not in params:
                continue
            url = urlsplit(params[key])
            if not (url.scheme or url.netloc) and url.path:
                assert (self.source.parent / unquote(url.path)).is_file(), (self.source, url.path)


assert len(LESSONS) == 20
functions_index = next(index for index, entry in enumerate(LESSONS) if entry["slug"] == "functions")
for entry in LESSONS[:functions_index]:
    sources = [entry["example"], entry["starter"], entry["solution"]]
    for source in sources:
        tree = ast.parse(source)
        assert not any(isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.Return))
                       for node in ast.walk(tree)), entry["slug"]
    for case in entry["cases"]:
        assert case[1] is None, (entry["slug"], case[0])
        if len(case) == 3:
            assert all(isinstance(statement, ast.Assign) for statement in ast.parse(case[2]).body)

for path in [ROOT / "index.html", *(ROOT / "lessons").glob("*.html")]:
    Links(path)

assert "Tuesday in the Library" in guide("When is chess club?", recorded_reply)
assert "Ask a question" in guide(" ", None)
assert "couldn't find" in guide("Where is cooking club?", None)
assert "AI reply unavailable" in guide("Where is chess club?", lambda question, source: "")
print("Navigation, assets and offline model example verified.")
