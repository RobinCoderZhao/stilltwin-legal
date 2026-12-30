"""Build the three static pages for each supported StowCam language."""
from html import escape as e
from pathlib import Path
from home import home
import json
import posixpath

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://robincoderzhao.github.io/stilltwin-legal/"
CONTACT = "414108176@qq.com"
LANGS = {"en": "English", "zh": "简体中文", "ja": "日本語", "es": "Español",
         "ko": "한국어", "fr": "Français", "de": "Deutsch"}
PAGES = {"support": "index.html", "privacy": "privacy/index.html", "terms": "privacy/terms.html"}
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
PRIVACY = "https://www.apple.com/legal/privacy/"
HOST = "https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection"
REFUND = "https://reportaproblem.apple.com/"


def tag(lang):
    return "zh-Hans" if lang == "zh" else lang


def path(lang, kind):
    return ("" if lang == "en" else lang + "/") + PAGES[kind]


def url(lang, kind):
    return BASE + path(lang, kind).removesuffix("index.html")


def external(href, text):
    return f'<p class="reference"><a href="{href}">{e(text)} ↗</a></p>'


def render(lang, page, data):
    target = ROOT / path(lang, page)
    target.parent.mkdir(parents=True, exist_ok=True)

    def rel(dest):
        return posixpath.relpath(dest, str(target.parent.relative_to(ROOT)))

    def link(kind, locale=lang):
        dest = rel(path(locale, kind))
        return dest.removesuffix("index.html") or "./"

    title = e(data["titles"][list(PAGES).index(page)])
    brand = e(data["brand"])
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{tag(k)}" href="{url(k, page)}">' for k in LANGS
    )
    choices = "".join(
        f'<a lang="{tag(k)}" hreflang="{tag(k)}" href="{link(page,k)}">{name}</a>'
        for k, name in LANGS.items() if k != lang
    )
    if page == "support":
        product = json.loads((ROOT / "content" / "home" / f"{lang}.json").read_text(encoding="utf-8"))
        html = home(lang, tag(lang), LANGS[lang], BASE, url("en", page), url(lang, page),
                    alternates, choices, link, rel, data, product, CONTACT)
        target.write_text(html, encoding="utf-8")
        return

    def nav_link(kind, label):
        dest = link(kind) + ("#support" if kind == "support" else "")
        current = ' aria-current="page"' if kind == page else ""
        return f'<a href="{dest}"{current}>{e(label)}</a>'

    nav = "".join(nav_link(k, label) for k, label in zip(PAGES, data["titles"]))
    (heading, intro), *sections = data[page]
    blocks = []
    for i, (question, answer) in enumerate(sections, 1):
        anchor = "choices" if page == "privacy" and i == 4 else f"section-{i}"
        more = ""
        if page == "privacy" and i == 5:
            more = external(PRIVACY, "Apple · " + data["titles"][1])
        elif page == "privacy" and i == 6:
            more = external(HOST, "GitHub Pages")
        elif page == "terms" and i == 4:
            more = external(REFUND, "reportaproblem.apple.com")
        blocks.append(f'<section id="{anchor}"><h2>{e(question)}</h2><p>{e(answer)}</p>{more}</section>')

    lead = external(EULA, "Apple Standard EULA") if page == "terms" else ""
    contact = f'''<aside class="contact">
<h2>{e(data["email"])}</h2>
<a class="mail" href="mailto:{CONTACT}?subject=StowCam">{CONTACT} ↗</a>
<p>{e(data["help"])}</p>
</aside>'''
    content = "\n".join(blocks)
    content += contact
    html = f'''<!doctype html>
<html lang="{tag(lang)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{brand} · {title}</title>
<meta name="description" content="{e(intro)}">
<meta name="referrer" content="no-referrer">
<link rel="canonical" href="{url(lang,page)}">
<link rel="alternate" hreflang="x-default" href="{url("en",page)}">
{alternates}
<link rel="stylesheet" href="{rel("assets/style.css")}">
<link rel="icon" href="{rel("assets/icon.png")}">
</head>
<body id="top">
<header><div class="bar">
<a class="brand" href="{link('support')}"><img src="{rel('assets/icon.png')}" width="44" height="44" alt="">{brand}</a>
<details class="language"><summary aria-label="{e(data['language'])} · {LANGS[lang]}"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4" ry="9.5"/><path d="M3 9h18M3 15h18"/></svg>{LANGS[lang]} <span aria-hidden="true">⌄</span></summary>
<div>{choices}</div></details>
</div><nav>{nav}</nav></header>
<main>
<div class="intro">
<p class="stamp">iPhone · iPad <span> / </span> <time datetime="2026-12-29">{e(data["updated"])}</time></p>
<h1>{e(heading)}</h1><p>{e(intro)}</p>{lead}
</div>
{content}
</main>
<footer>
<a href="{link('privacy')}#choices">{e(data["choices"])}</a>
<a href="{link('terms')}">{e(data["titles"][2])}</a>
<a href="#top">{e(data["top"])} ↑</a>
</footer>
</body>
</html>
'''
    target.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    for language in LANGS:
        copy = json.loads((ROOT / "content" / f"{language}.json").read_text(encoding="utf-8"))
        assert [len(copy[k]) for k in PAGES] == [10, 8, 6]
        for kind in PAGES:
            render(language, kind, copy)
    urls = [url(k, page) for k in LANGS for page in PAGES]
    (ROOT / "sitemap.txt").write_text("\n".join(urls) + "\n", encoding="utf-8")
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml.extend(f'  <url><loc>{e(value)}</loc></url>' for value in urls)
    (ROOT / "sitemap.xml").write_text("\n".join(xml) + "\n</urlset>\n", encoding="utf-8")
    print(f"Built {len(LANGS) * len(PAGES)} pages.")
