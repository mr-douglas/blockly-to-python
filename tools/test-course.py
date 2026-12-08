"""Check course navigation, shared assets and the offline local-model example."""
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
for path in [ROOT / "index.html", *(ROOT / "lessons").glob("*.html")]:
    Links(path)

assert "Tuesday in the Library" in guide("When is chess club?", recorded_reply)
assert "Ask a question" in guide(" ", None)
assert "couldn't find" in guide("Where is cooking club?", None)
assert "AI reply unavailable" in guide("Where is chess club?", lambda question, source: "")
print("Navigation, assets and offline model example verified.")
