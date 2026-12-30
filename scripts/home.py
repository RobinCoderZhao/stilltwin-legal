"""Public product and support page. All interactions use ordinary HTML controls."""
from html import escape as esc

# Set this to the verified App Store page only after the public release.
STORE_URL = None

ICONS = {
    "globe": '<circle cx="12" cy="12" r="9.3"/><ellipse cx="12" cy="12" rx="4.1" ry="9.3"/><path d="M3 9h18M3 15h18"/>',
    "down": '<path d="m6.5 9.5 5.5 5.4 5.5-5.4"/>',
    "arrow": '<path d="M12 3v17m-7-7 7 7 7-7"/>',
    "right": '<path d="M4 12h16m-7-7 7 7-7 7"/>',
    "next": '<path d="m9 5 7 7-7 7"/>',
    "external": '<path d="M5 19 19 5M7 5h12v12"/>',
    "up": '<path d="M12 21V4m-7 7 7-7 7 7"/>',
    "camera": '<path d="M4 6.5h3.5L9 4h6l1.5 2.5H20a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-10a2 2 0 0 1 2-2Z"/><circle cx="12" cy="13" r="4.2"/>',
    "lock": '<rect x="4.5" y="10" width="15" height="11" rx="3"/><path d="M7.5 10V7a4.5 4.5 0 1 1 9 0v3M12 14.4v2.3"/>',
    "face": '<path d="M2.2 8V5.6a3.4 3.4 0 0 1 3.4-3.4H8m8 0h2.4a3.4 3.4 0 0 1 3.4 3.4V8m0 8v2.4a3.4 3.4 0 0 1-3.4 3.4H16m-8 0H5.6a3.4 3.4 0 0 1-3.4-3.4V16M7.8 8.4v2m8.4-2v2m-4.2-2v4.1q0 1.3-1.1 1.3M8.5 16q3.5 3 7 0"/>',
    "person": '<circle cx="10" cy="7" r="4"/><path d="M2.5 20a7.5 6.3 0 0 1 10.7-5.7M15 18l2.1 2.1 4.8-5.2"/>',
    "shield": '<path d="m12 2 8.1 3.3v6c0 4.6-3.9 8.5-8.1 10.6-4.2-2.1-8.1-6-8.1-10.6v-6Z"/><path d="m8.5 11.7 2.6 2.6 4.7-5"/>',
    "copy": '<rect x="8" y="8" width="13" height="13" rx="3"/><path d="M15 5.5A2.5 2.5 0 0 0 12.5 3h-7A2.5 2.5 0 0 0 3 5.5v7A2.5 2.5 0 0 0 5.5 15"/>',
    "photo": '<rect x="2" y="4" width="20" height="16" rx="3"/><circle cx="8" cy="9" r="1.6"/><path d="m4 19 5-5 3 3 5-6 5 5"/>',
    "empty": '<path d="m3 3 18 18M8 4h11a3 3 0 0 1 3 3v9M2 8v9a3 3 0 0 0 3 3h11M4 19l5-5 3 3"/>',
    "check": '<path d="m4 12 5 5L20 6"/>',
    "info": '<circle cx="12" cy="12" r="9.5"/><path d="M12 11v5M12 7.6v.2"/>',
    "mail": '<rect x="2" y="4.5" width="20" height="15" rx="3"/><path d="m3 6 9 7 9-7"/>',
}


def icon(key):
    return (f'<svg class="glyph" aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" '
            f'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" '
            f'stroke-linejoin="round">{ICONS[key]}</svg>')


def home(locale, lang, name, base, en, canonical, alternates, choices, link, rel,
         data, copy, contact):
    def t(key):
        return esc(copy[key])

    def img(name):
        return rel("assets/images/" + name)

    def phone(screen, alt, hero=False):
        loading = 'fetchpriority="high"' if hero else 'loading="lazy"'
        return f'''<div class="phone {screen}">
          <img width="660" height="1435" src="{img(locale + "-" + screen + ".webp")}"
               alt="{esc(alt)}" {loading} decoding="async">
          <span class="island" aria-hidden="true"></span></div>'''

    def radio(group, index, content, hint=""):
        ident = f"{group}-{index}"
        first = " checked" if index == 0 else ""
        described = f' aria-describedby="{hint}"' if hint else ""
        return (f'<input class="selector" type="radio" name="{group}" id="{ident}"{first}{described}>'
                f'<label for="{ident}">{content}</label>')

    nav = "".join(f'<a href="#{target}">{esc(text)}</a>' for target, text in
                  zip(("demo", "privacy", "pro", "faq"), copy["nav"]))
    mark = (f'<a class="brand" href="#top"><img src="{img("mark.webp")}" alt="" '
            f'width="42" height="42">{esc(data["brand"])}</a>')
    cta = (f'<a class="action" href="{STORE_URL}">{t("download")}{icon("external")}</a>'
           if STORE_URL else f'<a class="action" href="#demo">{t("demoLink")}{icon("arrow")}</a>')
    secondary = (f'<a class="text-link" href="#demo">{t("demoLink")}{icon("arrow")}</a>'
                 if STORE_URL else f'<a class="text-link" href="#privacy">{t("privacyLink")}{icon("next")}</a>')
    status = "" if STORE_URL else f'<p class="soon">{t("coming")}</p>'
    strip = "".join(f'<li>{icon(k)}{esc(label)}</li>' for k, label in
                    zip(("lock", "face", "person", "shield"), copy["strip"]))
    tabs = "".join(radio("save", i, esc(text), f"caption-{i}") for i, text in enumerate(copy["tabs"]))
    notes = "".join(f'<p id="caption-{i}">{esc(text)}</p>' for i, text in enumerate(copy["demoCaptions"]))
    photo = f'<img src="{img("coast.webp")}" width="864" height="1152" alt="" loading="lazy" decoding="async">'
    saved, deleted, skipped, encrypted, kept = map(esc, copy["states"])
    cards = f'''<div class="copies">
      <figure class="photos"><figcaption>{icon("photo")}{esc(copy["destinations"][0])}</figcaption>
        <div class="example">{photo}
        <span class="tag">{icon("check")}{saved}</span>
        <span class="empty">{icon("empty")}<span class="deleted">{deleted}</span><span class="skipped">{skipped}</span></span></div>
      </figure>
      <figure class="private"><figcaption>{icon("lock")}{esc(copy["destinations"][1])}</figcaption>
        <div class="example">{photo}
        <span class="tag">{icon("lock")}<span class="encrypted">{encrypted}</span><span class="kept">{kept}</span></span></div>
      </figure>
    </div>'''
    frames, features = [], []
    # Keep native radio navigation and visible copy. Each choice shows its own localized screen.
    for i, (shot, glyph) in enumerate((("options", "shield"), ("lock", "face"), ("library", "photo"))):
        title, body = map(esc, copy["protections"][i])
        frames.append(phone(shot, copy["screens"][i]))
        label = (f'<span class="touch">{icon(glyph)}<span>{esc(copy["screens"][i])}</span></span>'
                 f'<span class="about"><strong>{title}</strong><span>{body}</span></span>{icon("next")}')
        features.append(radio("tour", i, label))
    plans = "".join(f'<article><p>{esc(plan)}</p><h3>{esc(limit)}</h3><p>{esc(text)}</p></article>'
                    for plan, limit, text in copy["plans"])
    answers = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
                      for q, a in data["support"][1:])
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t("title")}</title>
<meta name="description" content="{t("description")}">
<meta name="theme-color" content="#101114">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="max-image-preview:large">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="x-default" href="{en}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:site_name" content="StowCam">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{t("title")}">
<meta property="og:description" content="{t("description")}">
<meta property="og:image" content="{base}assets/images/share-{locale}.jpg">
<meta property="og:image:alt" content="{t("cameraAlt")}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{img("mark.webp")}">
<link rel="apple-touch-icon" href="{rel("assets/icon.png")}">
<link rel="stylesheet" href="{rel("assets/home.css")}">
</head>
<body id="top">
<a class="skip" href="#main">{t("skip")}</a>
<header>
  <div class="wrap bar">
    {mark}
    <nav aria-label="{t("menu")}">{nav}</nav>
    <div class="actions">
      <details class="language">
        <summary aria-label="{esc(data["language"])} · {name}">{icon("globe")}<span>{name}</span>{icon("down")}</summary>
        <div>{choices}</div>
      </details>
      <a class="support" href="#support">{t("support")}{icon("external")}</a>
    </div>
  </div>
</header>
<main id="main" itemscope itemtype="https://schema.org/SoftwareApplication">
  <meta itemprop="name" content="{esc(data["brand"])}">
  <meta itemprop="applicationCategory" content="PhotographyApplication">
  <meta itemprop="operatingSystem" content="iOS 17+, iPadOS 17+">
  <section class="hero">
    <div class="wrap hero-inner">
      <div class="hero-copy">
        <p class="eyebrow">{icon("camera")}{t("platform")}</p>
        <h1>{esc(copy["headline"][0])}<br><em>{esc(copy["headline"][1])}</em></h1>
        <p class="lead" itemprop="description">{t("lead")}</p>
        <div class="hero-buttons">{cta}{secondary}</div>
        {status}
      </div>
      <div class="hero-art">
        <div class="devices">
          {phone("camera", copy["cameraAlt"], True)}
          {phone("library", copy["galleryAlt"], True)}
        </div>
      </div>
    </div>
  </section>
  <ul class="wrap strip">{strip}</ul>
  <section class="wrap section demo" id="demo">
    <div class="intro">
      <p class="eyebrow">{icon("copy")}{t("demoLabel")}</p>
      <h2>{t("demoTitle")}</h2><p>{t("demoBody")}</p>
    </div>
    <fieldset class="experiment">
      <legend class="sr">{t("demoLabel")}</legend>
      {tabs}
      {cards}
      <div class="captions" aria-live="polite">{notes}</div>
    </fieldset>
    <p class="caution">{icon("info")}<span>{t("demoNote")}</span></p>
  </section>
  <section id="privacy" class="tour section">
    <div class="wrap tour-grid">
      <div class="intro">
        <p class="eyebrow">{icon("shield")}{t("privacyLabel")}</p>
        <h2>{t("privacyTitle")}</h2>
      </div>
      <fieldset class="features">
        <legend class="sr">{t("privacyLabel")}</legend>
        {"".join(features)}
        <div class="screens">{"".join(frames)}<small>{t("previewNote")}</small></div>
      </fieldset>
      <div class="boundary"><p>{t("privacyNote")}</p>
        <a class="text-link" href="{link("privacy")}">{esc(data["titles"][1])}{icon("right")}</a>
      </div>
    </div>
  </section>
  <section class="wrap section pricing" id="pro">
    <div class="intro"><p class="eyebrow">{t("priceLabel")}</p>
      <h2>{t("priceTitle")}</h2>
    </div>
    <div class="plans">{plans}</div>
    <p class="caution">{icon("info")}<span>{t("backup")}</span></p>
  </section>
  <section class="wrap section support-area" id="support">
    <aside>
      <h2>{t("contact")}</h2>
      <a class="mail" href="mailto:{contact}?subject=StowCam" aria-label="{t("contactLink")} · {contact}">{icon("mail")}{contact}</a>
      <p>{esc(data["help"])}</p>
    </aside>
    <div class="faq" id="faq">
      <h2>{t("faq")}</h2>
      {answers}
    </div>
  </section>
</main>
<footer>
  <div class="wrap foot">
    {mark}
    <nav><a href="{link("privacy")}">{esc(data["titles"][1])}</a>
    <a href="{link("privacy")}#choices">{esc(data["choices"])}</a>
    <a href="{link("terms")}">{esc(data["titles"][2])}</a>
    <a href="#support">{t("support")}</a></nav>
    <a class="top" href="#top" aria-label="{esc(data["top"])}">{icon("up")}</a>
  </div>
</footer>
</body>
</html>
'''
