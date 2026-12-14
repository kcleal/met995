"""Build reveal.js decks from the markdown sources in slides_md/.

Markdown conventions (see slides_md/README.md):
  +++ ... +++          front matter at the top of the file (title, subtitle, footer)
  ---                  a line on its own separates slides
  <!-- .slide: ... --> attributes for the <section> (class, data-background-*)
  Note:                everything after this line becomes speaker notes
  <div markdown="1">   lets markdown be used inside HTML blocks
  <pre class="filebox" data-file="examples/x.txt" data-label="..."></pre>
                       a scrollable box holding slides_md/examples/x.txt (real file excerpts)
  <div class="svgfile" data-file="figures/x.svg"></div>
                       a drawing from slides_md/figures/, inlined at build time (editable in
                       Inkscape; add data-style="max-height:225px" to limit its height)
"""
from __future__ import annotations

import html
import re
import subprocess
import sys
import time
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "slides_md"
OUT = ROOT / "reveal"

REVEAL = "https://cdnjs.cloudflare.com/ajax/libs/reveal.js/5.2.1"
EXTENSIONS = ["md_in_html", "tables", "fenced_code", "attr_list", "sane_lists"]

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{reveal}/reset.min.css">
<link rel="stylesheet" href="{reveal}/reveal.min.css">
<link rel="stylesheet" href="{reveal}/plugin/highlight/monokai.min.css">
<script>try{{if(localStorage.getItem("met995-theme")==="light")document.documentElement.dataset.theme="light"}}catch(e){{}}</script>
<link rel="stylesheet" href="assets/theme.css?v={version}">
<link rel="stylesheet" href="assets/gw-views.css?v={version}">
</head>
<body>
<div class="reveal">
<div class="deck-footer"><a class="deck-home" href="index.html" title="Back to the course home page" aria-label="Course home page"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M8 1.5 1 8h2v6.5h3.6V10h2.8v4.5H13V8h2z" fill="currentColor"/></svg></a><button class="deck-theme" type="button" title="Switch between dark and light slides" aria-label="Switch between dark and light slides"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><circle cx="8" cy="8" r="6.2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M8 1.8a6.2 6.2 0 0 1 0 12.4z" fill="currentColor"/></svg></button>{footer}</div>
<div class="slides">
{slides}
</div>
</div>
<script src="{reveal}/reveal.min.js"></script>
<script src="{reveal}/plugin/notes/notes.min.js"></script>
<script src="{reveal}/plugin/highlight/highlight.min.js"></script>
<script src="{reveal}/plugin/zoom/zoom.min.js"></script>
<script src="{reveal}/plugin/search/search.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/igv@3.8.9/dist/igv.min.js"></script>
<script src="assets/seq-anim.js?v={version}"></script>
<script src="assets/deck.js?v={version}"></script>
<script src="assets/mynotes.js?v={version}"></script>
<script type="module" src="assets/gw-views.js?v={version}"></script>
</body>
</html>
"""

FILEBOX = re.compile(r'<pre class="filebox([^"]*)" data-file="([^"]+)"(?: data-label="([^"]*)")?></pre>')
LINE_KEY = re.compile(r"^(@[A-Z]{2}(?=\t)|##[A-Za-z_-]+|#CHROM\b.*)", re.M)


def fill_fileboxes(html_body: str) -> str:
    """Replace each empty <pre class="filebox" data-file=...> with the file's text."""
    def fill(match: re.Match) -> str:
        extra, name, label = match.groups()
        text = html.escape((SRC / name).read_text(encoding="utf-8").rstrip("\n"), quote=False)
        text = LINE_KEY.sub(r'<span class="k">\1</span>', text)
        head = f'<div class="filebox-label">{label}</div>' if label else ""
        return f'<div class="filebox-wrap">{head}<pre class="filebox{extra}" tabindex="0">{text}</pre></div>'
    return FILEBOX.sub(fill, html_body)


SVGFILE = re.compile(r'<div class="svgfile" data-file="([^"]+)"(?: data-style="([^"]*)")?></div>')
_SVG_EDITOR_JUNK = re.compile(r"<\?xml.*?\?>|<!--.*?-->|<!DOCTYPE.*?>|<sodipodi:namedview\b.*?(?:/>|</sodipodi:namedview>)"
                              r"|<metadata\b.*?</metadata>", re.S)


def fill_svgfiles(html_body: str) -> str:
    """Inline slides_md/figures/x.svg where a slide says <div class="svgfile" data-file="figures/x.svg"></div>.

    The files are ordinary SVGs that can be edited in Inkscape; the XML header, comments and
    editor metadata are dropped on the way in. data-style="max-height:225px" on the div sets a
    style on the <svg>; class="diagram" is added if an editor removed it.
    """
    def fill(match: re.Match) -> str:
        svg = _SVG_EDITOR_JUNK.sub("", (SRC / match.group(1)).read_text(encoding="utf-8")).strip()
        root = re.match(r"<svg\b[^>]*>", svg)
        if root is None:
            raise SystemExit(f"{match.group(1)}: no <svg> root element")
        tag = root.group(0)
        if not re.search(r'\bclass="[^"]*\bdiagram\b', tag):
            tag = tag[:4] + ' class="diagram"' + tag[4:]
        if match.group(2):
            tag = re.sub(r'\sstyle="[^"]*"', "", tag)
            tag = tag[:4] + f' style="{match.group(2)}"' + tag[4:]
        return "<div>" + tag + svg[root.end():] + "</div>"
    return SVGFILE.sub(fill, html_body)


SLIDE_ATTR = re.compile(r"^<!--\s*\.slide:\s*(.*?)\s*-->\s*$", re.M)


def parse_front_matter(text: str) -> tuple[dict[str, str], str]:
    meta: dict[str, str] = {}
    if text.startswith("+++"):
        head, _, text = text[3:].partition("\n+++")
        for line in head.strip().splitlines():
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
    return meta, text


def render_slide(chunk: str) -> str:
    attrs = ""
    match = SLIDE_ATTR.search(chunk)
    if match:
        attrs = " " + match.group(1)
        chunk = SLIDE_ATTR.sub("", chunk, count=1)
    body, notes = _split_notes(chunk)
    html_body = fill_svgfiles(fill_fileboxes(markdown.markdown(body.strip(), extensions=EXTENSIONS)))
    opened, closed = len(re.findall(r"<div\b", html_body)), html_body.count("</div>")
    if opened != closed:
        heading = re.search(r"<h[12][^>]*>(.*?)</h[12]>", html_body)
        print(f"  WARNING: unbalanced <div> ({opened} open, {closed} close) on slide "
              f"'{heading.group(1) if heading else body.strip()[:40]}'", file=sys.stderr)
    aside = ""
    if notes.strip():
        aside = '\n<aside class="notes">' + markdown.markdown(notes.strip(), extensions=EXTENSIONS) + "</aside>"
    return f"<section{attrs}>\n{html_body}{aside}\n</section>"


def _split_notes(chunk: str) -> tuple[str, str]:
    parts = re.split(r"^Note:[ \t]*", chunk, maxsplit=1, flags=re.M)
    return (parts[0], parts[1]) if len(parts) == 2 else (chunk, "")


def build(md_path: Path) -> Path:
    meta, text = parse_front_matter(md_path.read_text(encoding="utf-8"))
    chunks = re.split(r"^---[ \t]*$", text, flags=re.M)
    slides = "\n".join(render_slide(c) for c in chunks if c.strip())
    out = OUT / (md_path.stem + ".html")
    out.write_text(
        TEMPLATE.format(
            title=html.escape(meta.get("title", md_path.stem)),
            footer=html.escape(meta.get("footer", "")),
            slides=slides,
            reveal=REVEAL,
            version=int(time.time()),
        ),
        encoding="utf-8",
    )
    return out


def sync_gw() -> None:
    """Refresh reveal/gw/ when the GW repository holds a newer WebAssembly build."""
    try:
        subprocess.run(["bash", str(ROOT / "src/bundle/vendor_gw.sh"), "--if-newer"], check=False)
    except OSError:
        pass


if __name__ == "__main__":
    sync_gw()
    targets = [Path(p) for p in sys.argv[1:]] or sorted(SRC.glob("day*.md"))
    for md in targets:
        print("built", build(md).relative_to(ROOT))
