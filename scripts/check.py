"""Verify static pages and assets, optionally comparing with the published site."""
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from urllib.parse import urlparse, urljoin
from urllib.request import urlopen, Request
import json
import re
import sys
import xml.etree.ElementTree as ET

from build import BASE, CONTACT, LANGS, PAGES, ROOT, path, tag, url
from home import STORE_URL


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.targets = set()
        self.links = []
        self.labels = []
        self.inputs = []
        self.alts = set()
        self.headings = 0
        self.canonical = None
        self.lang = None
        self.metadata = {}
        self.feed(text)

    def handle_starttag(self, node, attrs):
        a = dict(attrs)
        if node == "html":
            self.lang = a["lang"]
        if node == "h1":
            self.headings += 1
        if "id" in a:
            assert a["id"] not in self.targets, a["id"]
            self.targets.add(a["id"])
        if node == "link" and a.get("rel") == "canonical":
            self.canonical = a["href"]
        if node == "link" and a.get("rel") == "alternate":
            self.alts.add((a["hreflang"], a["href"]))
        if node == "meta" and "content" in a:
            self.metadata[a.get("property", a.get("name"))] = a["content"]
        if node == "label":
            self.labels.append(a["for"])
        if node == "input":
            assert a["type"] == "radio"
            self.inputs.append(a["id"])
        if node == "img":
            assert "alt" in a and int(a["width"]) > 0 and int(a["height"]) > 0
        if node in ("script", "iframe", "form", "object", "embed") or any(k.startswith("on") for k in a):
            raise ValueError("Unexpected active content")
        for key in ("src", "href", "aria-describedby"):
            if key in a:
                dest = "#" + a[key] if key == "aria-describedby" else a[key]
                if key == "src":
                    assert not urlparse(dest).scheme and not urlparse(dest).netloc and not dest.startswith("/")
                self.links.append(dest)


def structure(value):
    if isinstance(value, dict):
        return {key: structure(v) for key, v in value.items()}
    if isinstance(value, list):
        return [structure(v) for v in value]
    assert isinstance(value, str) and value.strip()
    return str


files = {}
pages = {}
template = structure(json.loads((ROOT / "content/home/en.json").read_text()))
for lang in LANGS:
    product = json.loads((ROOT / "content/home" / f"{lang}.json").read_text())
    assert structure(product) == template, lang
    for kind in PAGES:
        key = url(lang, kind)
        files[key] = (ROOT / path(lang, kind)).read_bytes()
        doc = pages[key] = Page(files[key].decode())
        assert doc.lang == tag(lang) and doc.canonical == key and doc.headings == 1, key
        expected = {(tag(local), url(local, kind)) for local in LANGS}
        assert doc.alts == expected | {("x-default", url("en", kind))}, key
        assert any(a.startswith("mailto:" + CONTACT) for a in doc.links), key
        if kind == "support":
            assert {"support", "faq", "privacy", "demo", "pro"} <= doc.targets
            assert len(doc.inputs) == 6 and doc.labels == doc.inputs
            assert doc.metadata["og:url"] == key and doc.metadata["og:title"] == product["title"]
            assert doc.metadata["og:image"] == BASE + f"assets/images/share-{lang}.jpg"
            doc.links.append(doc.metadata["og:image"])
            stores = [s for s in doc.links if urlparse(s).hostname == "apps.apple.com"]
            assert stores == ([STORE_URL] if STORE_URL else []), key

for item in (ROOT / "assets").rglob("*"):
    if item.is_file() and item.suffix in (".png", ".css", ".webp", ".jpg"):
        files[BASE + item.relative_to(ROOT).as_posix()] = item.read_bytes()
for key, doc in pages.items():
    for href in doc.links:
        dest = urlparse(urljoin(key, href))
        assert dest.scheme in ("https", "mailto"), (key, href)
        if dest.hostname != urlparse(BASE).hostname:
            continue
        target = dest._replace(fragment="").geturl()
        assert target in files, (key, href)
        if dest.fragment:
            assert dest.fragment in pages[target].targets, (key, href)
for key, data in files.items():
    if key.endswith(".css"):
        assert b"@import" not in data
        for ref in re.findall(r'url\(([^)]+)\)', data.decode()):
            assert urljoin(key, ref.strip("'\" ")) in files, (key, ref)

for name in ("sitemap.xml", "sitemap.txt"):
    files[BASE + name] = (ROOT / name).read_bytes()
locations = [node.text for node in ET.fromstring(files[BASE + "sitemap.xml"]).findall(".//{*}loc")]
assert list(pages) == locations == files[BASE + "sitemap.txt"].decode().splitlines()
print(f"Verified {len(pages)} pages and {len(files) - len(pages)} assets including sitemaps.")


def check_remote(key):
    req = Request(key, headers={"User-Agent": "StowCam-Pages-Check/1.0", "Cache-Control": "no-cache"})
    with urlopen(req, timeout=25) as response:
        if response.status != 200 or response.geturl() != key or response.read() != files[key]:
            raise RuntimeError(f"Unexpected response for {key}")
    print("200 OK", key, flush=True)


if "--online" in sys.argv:
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(check_remote, files))
