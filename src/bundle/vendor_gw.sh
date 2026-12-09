#!/usr/bin/env bash
# Copy a GW WebAssembly build into reveal/gw/ so the course site serves its own copy.
#
#   bash src/bundle/vendor_gw.sh [--if-newer] [GW_WASM_DIR]   # default ~/CLionProjects/gw/deps/wasm
#
# --if-newer does nothing unless GW_WASM_DIR/gw.wasm is newer than the copy in reveal/gw/.
# build_reveal.py and serve.py call it that way, so a fresh `make -C deps/wasm` in the GW
# repository reaches the decks, the explorer and the samtools sandbox on the next build
# or server start. The bundle manifest is rewritten afterwards.
#
# GW must come from the course site itself: the course service worker (reveal/sw.js) only
# answers requests from pages it controls, so a GW loaded from kcleal.github.io/gw/app/
# would not see the cached teaching bundle. Mirrors GW's Pages packaging: .mjs files are
# renamed .js (GitHub Pages serves .mjs without a JavaScript MIME type).
set -euo pipefail
IF_NEWER=0
if [ "${1:-}" = "--if-newer" ]; then IF_NEWER=1; shift; fi
SRC=${1:-${GW_WASM_DIR:-$HOME/CLionProjects/gw/deps/wasm}}
cd "$(dirname "$0")/../.."
OUT=reveal/gw
if [ ! -f "$SRC/gw.wasm" ]; then
  [ "$IF_NEWER" = 1 ] && exit 0
  echo "No GW build at $SRC (run: make -C $SRC)" >&2; exit 1
fi
if [ "$IF_NEWER" = 1 ] && [ -f "$OUT/gw.wasm" ] && [ ! "$SRC/gw.wasm" -nt "$OUT/gw.wasm" ]; then exit 0; fi
mkdir -p "$OUT"
cp -p "$SRC/gw.wasm" "$SRC/gw.data" "$OUT/"
# The Emscripten file packager labels gw.data with the absolute build path: strip it, so no
# local directory or user name is published.
ABS=$(cd "$SRC" && pwd)
sed "s|\./online-files\.mjs|./online-files.js|g; s|$ABS/||g" "$SRC/gw.js" > "$OUT/gw.js"
if grep -q "$HOME" "$OUT/gw.js"; then echo "gw.js still contains a local path" >&2; exit 1; fi
sed 's|\./local-files\.mjs|./local-files.js|g' "$SRC/local-files.mjs" > "$OUT/local-files.js"
sed 's|\./local-files\.mjs|./local-files.js|g; s|\./online-files\.mjs|./online-files.js|g' "$SRC/online-files.mjs" > "$OUT/online-files.js"
sed 's|local-files\.mjs|local-files.js|g; s|online-files\.mjs|online-files.js|g; s|<script async src=|<script>window.GW_ARGS=[];</script><script async src=|' \
    "$SRC/gw.html" > "$OUT/index.html"
sed "s|url = './gw.html'|url = new URL('./index.html', import.meta.url).href|" "$SRC/embed.mjs" > "$OUT/embed.js"
grep -q "import.meta.url" "$OUT/embed.js"
grep -q "online-files.js" "$OUT/gw.js"
{ git -C "$SRC" log -1 --format='GW %h %cs' 2>/dev/null || echo "GW (unknown commit)"
  echo "wasm built $(date -r "$SRC/gw.wasm" '+%Y-%m-%d %H:%M')"
  git -C "$SRC" status --short -- ../../src . 2>/dev/null | head -1 | sed 's/^/uncommitted changes: /'
} > "$OUT/VERSION" || true
echo "GW vendored into $OUT: $(head -2 "$OUT/VERSION" | tr '\n' ' ')"
PY=python3; [ -x "$HOME/miniconda3/bin/python3" ] && PY="$HOME/miniconda3/bin/python3"
"$PY" src/bundle/make_manifest.py | tail -1
