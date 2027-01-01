#!/usr/bin/env python3
"""Puts the current GitHub avatar in the banner and builds the light theme from assets/dark."""
import base64, pathlib, re, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DARK, LIGHT = ROOT / "assets/dark", ROOT / "assets/light"
AVATAR_URL = "https://github.com/AmirVoid12.png?size=256"

COLORS = {
    "0a4148": "d5f5f0", "05191d": "f1fbfa", "010607": "ffffff", "010708": "ffffff",
    "f0fffd": "083b40", "76f0e1": "0f766e", "e6fffb": "0f2e31", "8ff7ea": "0f6b66",
    "6fb9b3": "3f6f6c", "7fb4ae": "4b6f6c", "5f9d98": "55807d", "5eead4": "0d9488",
    "7ff5e6": "0f8f85", "2de2d0": "14b8a6", "e4fffb": "2dd4bf", "b8fff5": "0b5d57",
}

def avatar():
    with urllib.request.urlopen(AVATAR_URL, timeout=30) as r:
        kind = r.headers.get_content_type()
        if not kind.startswith("image/"):
            raise SystemExit(f"avatar: unexpected content type {kind}")
        return f"data:{kind};base64,{base64.b64encode(r.read()).decode()}"

def main():
    banner = DARK / "banner.svg"
    svg = banner.read_text()
    svg, n = re.subn(r'(<image id="avatar" href=")[^"]*(")', lambda m: m[1] + avatar() + m[2], svg)
    if n != 1:
        raise SystemExit("banner.svg: avatar placeholder not found")
    banner.write_text(svg)
    LIGHT.mkdir(exist_ok=True)
    pattern = re.compile("#(" + "|".join(COLORS) + r")\b")
    for src in DARK.glob("*.svg"):
        (LIGHT / src.name).write_text(pattern.sub(lambda m: "#" + COLORS[m[1]], src.read_text()))

if __name__ == "__main__":
    main()
