"""Check localized mappings and local links. Optionally verify published content."""
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from urllib.parse import urlparse, urljoin
from urllib.request import urlopen, Request
import sys

from build import BASE, CONTACT, LANGS, PAGES, ROOT, path, tag, url


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.targets = set()
        self.links = []
        self.alts = set()
        self.headings = 0
        self.canonical = None
        self.lang = None
        self.feed(text)

    def handle_starttag(self, node, attrs):
        a = dict(attrs)
        if node == "html":
            self.lang = a["lang"]
        if node == "h1":
            self.headings += 1
        if "id" in a:
            assert a["id"] not in self.targets
            self.targets.add(a["id"])
        if node == "link" and a.get("rel") == "canonical":
            self.canonical = a["href"]
        if node == "link" and a.get("rel") == "alternate":
            self.alts.add((a["hreflang"], a["href"]))
        if node == "script":
            raise ValueError("Unexpected script")
        for key in ("src", "href"):
            if key in a:
                self.links.append(a[key])


files = {}
for lang in LANGS:
    for kind in PAGES:
        key = url(lang, kind)
        files[key] = (ROOT / path(lang, kind)).read_bytes()
        doc = Page(files[key].decode())
        assert doc.lang == tag(lang) and doc.canonical == key and doc.headings == 1, key
        assert all((tag(local), url(local, kind)) in doc.alts for local in LANGS), key
        assert any(a.startswith("mailto:" + CONTACT) for a in doc.links), key
        assert all(urljoin(key, a) in [url(lang, kind) for lang in LANGS for kind in PAGES]
                   for a in doc.links if a.startswith(BASE)), key

for name in ("assets/icon.png", "assets/style.css"):
    files[BASE + name] = (ROOT / name).read_bytes()

for key, content in files.items():
    if not key.endswith(("/", ".html")):
        continue
    doc = Page(content.decode())
    for href in doc.links:
        dest = urlparse(urljoin(key, href))
        if dest.scheme == "mailto" or dest.hostname != urlparse(BASE).hostname:
            continue
        base = dest._replace(fragment="").geturl()
        assert base in files, (key, href)
        if dest.fragment:
            assert dest.fragment in Page(files[base].decode()).targets, (key, href)
print("Verified all internal links, anchors, contact and alternate languages for 21 pages.")


def check_remote(key):
    with urlopen(Request(key, headers={"User-Agent": "StillTwin-Pages-Check/1.0"}), timeout=20) as response:
        if response.status != 200 or response.read() != files[key]:
            raise RuntimeError(f"Unexpected response for {key}")
    print("200 OK", key, flush=True)


if "--online" in sys.argv:
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(check_remote, files))
