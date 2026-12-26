#!/usr/bin/env python3
"""Avis « nouvelle version » affiche en bas des Reglages.

Chaque version charge depuis @main une image a son propre numero
(Theme/notice/X.Y.Z-en.svg et -fr.svg). Tant qu'elle est la derniere, l'image
est vide ; a la version suivante, ce script y ecrit l'avis. Les versions
publiees sans cette regle ne peuvent pas etre prevenues.

Usage, avant le minify d'une publication :
    python scripts/notice.py X.Y.Z Theme/ElegantFin-cinema-vX.Y.Z.css
Affiche les URL jsDelivr a purger apres le push.
"""
import io
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIR = ROOT / "Theme" / "notice"
TITLES = {"en": "New version available", "fr": "Nouvelle version disponible"}
EMPTY = '<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0"/>\n'


def notice(title: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="260" height="48" viewBox="0 0 260 48" '
        'font-family="Inter, Roboto, Arial, sans-serif" text-anchor="middle" fill="#fff">\n'
        '<rect x="0.5" y="0.5" width="259" height="47" rx="10" fill="#22234a" stroke="#775BF4"/>\n'
        f'<text x="130" y="21" font-size="13" font-weight="700">{title}</text>\n'
        '<text x="130" y="38" font-size="12" opacity="0.8">github.com/ElieMFR/ElegantFin</text>\n'
        "</svg>\n"
    )


def write(path: pathlib.Path, text: str) -> None:
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> int:
    if len(sys.argv) != 3 or not re.fullmatch(r"\d+\.\d+\.\d+", sys.argv[1]):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    version, css = sys.argv[1], pathlib.Path(sys.argv[2])
    source = css.read_bytes()
    updated, count = re.subn(rb"(/Theme/notice/)\d+\.\d+\.\d+(-(?:en|fr)\.svg)",
                             rb"\g<1>" + version.encode() + rb"\g<2>", source)
    if count != 2:
        print(f"ERREUR : {count} adresse(s) d'avis dans {css}, 2 attendues", file=sys.stderr)
        return 1
    css.write_bytes(updated)
    DIR.mkdir(exist_ok=True)
    purge = []
    for old in sorted(DIR.glob("*.svg")):
        number, lang = old.stem.rsplit("-", 1)
        if number != version and old.read_text(encoding="utf-8") != notice(TITLES[lang]):
            write(old, notice(TITLES[lang]))
            purge.append(old.name)
    for lang in TITLES:
        write(DIR / f"{version}-{lang}.svg", EMPTY)
    for name in purge:
        print(f"https://purge.jsdelivr.net/gh/ElieMFR/ElegantFin@main/Theme/notice/{name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
