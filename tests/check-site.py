#!/usr/bin/env python3
"""The site's pages agree with each other. Run it from anywhere; exit 1 on a finding.

  python3 tests/check-site.py          check
  python3 tests/check-site.py --fix    copy the homepage's header and footer to
                                       every other page first, then check

There is no build step, so the header and footer are written out in every page;
this is what keeps them one. Also: every link and #address inside the site
lands on something, every page is in the sitemap and says its own address, and
every page is linked from the header or footer.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = (('<header class="header">', "</header>"), ('<footer class="footer">', "</footer>"))


def part(text, start, end):
    a = text.find(start)
    b = text.find(end, a)
    return (a, b) if a >= 0 and b >= 0 else None


def main():
    pages = {p: p.read_text(encoding="utf-8") for p in sorted(ROOT.rglob("index.html")) if ".git" not in p.parts}
    home = pages[ROOT / "index.html"]
    bad = []
    for start, end in PARTS:
        a, b = part(home, start, end)
        for p, text in pages.items():
            at = part(text, start, end)
            if at is None:
                bad.append(f"{p.relative_to(ROOT)}: no {start}")
            elif text[at[0]:at[1]] != home[a:b]:
                if "--fix" in sys.argv:
                    pages[p] = text = text[:at[0]] + home[a:b] + text[at[1]:]
                    p.write_text(text, encoding="utf-8")
                    print("fixed", p.relative_to(ROOT), start)
                else:
                    bad.append(f"{p.relative_to(ROOT)}: its {start} is not the homepage's (--fix copies it)")

    def address(p):
        d = p.parent.relative_to(ROOT).as_posix()
        return "/" if d == "." else f"/{d}/"

    ids = {address(p): set(re.findall(r'\bid="([^"]+)"', t)) for p, t in pages.items()}
    sitemap = (ROOT / "sitemap.xml").read_text()
    versions = set()
    chrome = "".join(home[slice(*part(home, *x))] for x in PARTS)
    for p, text in pages.items():
        here, name = address(p), p.relative_to(ROOT)
        # links written in the page, and the ones its old-address map sends people to
        links = re.findall(r'href="([^"]+)"', text)
        for m in re.findall(r"var m = (\{[^}]*\})", text):
            links += re.findall(r':"([^"]+)"', m)
        for link in links:
            link = link.replace("https://shani.dev/", "/", 1)
            if not link.startswith(("/", "#")) or link.startswith("//"):
                continue
            path, _, frag = link.partition("#")
            path = path.split("?")[0] or here
            if path in ids:
                if frag and frag not in ids[path]:
                    bad.append(f"{name}: {link} - no such section")
            elif not (ROOT / path.lstrip("/")).is_file():
                bad.append(f"{name}: {link} - no such page or file")
        if f"<loc>https://shani.dev{here}</loc>" not in sitemap:
            bad.append(f"{name}: not in sitemap.xml")
        if f'<link rel="canonical" href="https://shani.dev{here}"' not in text:
            bad.append(f"{name}: its canonical address is not https://shani.dev{here}")
        if here != "/" and f'href="{here}"' not in chrome:
            bad.append(f"{name}: not in the header or footer")
        if len(re.findall(r"<h1\b", text)) != 1:
            bad.append(f"{name}: needs exactly one h1")
        versions |= set(re.findall(r"\?v=([\w-]+)", text))
    if len(versions) != 1:
        bad.append(f"pages load different versions of the css/js: {sorted(versions)}")
    print("\n".join(bad) if bad else f"{len(pages)} pages agree")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
