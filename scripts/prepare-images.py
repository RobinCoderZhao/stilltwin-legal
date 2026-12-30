"""Encode StowCam's approved store screenshots for the web. Requires cwebp."""
from pathlib import Path
from subprocess import run
import sys

ROOT = Path(__file__).resolve().parents[1]
STORE = (Path(sys.argv[1]) if len(sys.argv) > 1 else
         ROOT.parent / "photo/artifacts/Archives/1.0.0-2")
LOCALES = {"en": "en-US", "zh": "zh-Hans", "ja": "ja", "ko": "ko",
           "es": "es-ES", "fr": "fr-FR", "de": "de-DE"}
DEST = ROOT / "assets/images"


def encode(source, name, width, quality=90):
    run(["cwebp", "-quiet", "-m", "6", "-q", str(quality), "-sharp_yuv",
         "-metadata", "none", "-resize", str(width), "0", str(source),
         "-o", str(DEST / name)], check=True)


DEST.mkdir(exist_ok=True)
encode(ROOT / "assets/icon.png", "mark.webp", 144, 96)
encode(STORE / "Artwork/Coast.png", "coast.webp", 864, 86)
for lang, locale in LOCALES.items():
    for index, screen in enumerate(("camera", "options", "library", "lock"), 1):
        source = STORE / "Raw" / "Phone" / locale / f"{index}-{screen}.png"
        encode(source, f"{lang}-{screen}.webp", 660)
    print("Encoded", lang, flush=True)
