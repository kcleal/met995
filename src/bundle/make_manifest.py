#!/usr/bin/env python3
"""Write reveal/bundle/manifest.json: every file "Fetch bundle" stores in the browser cache.

    python3 src/bundle/make_manifest.py

Run after build_reads.sh, build_practice.sh, vendor_gw.sh or editing views.json. The version is a hash of
the file contents, so index.html can tell students when their cached copy is out of date.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "reveal"
GROUPS = [
    ("GW genome viewer", "gw", lambda p: p.name != "VERSION"),
    ("Annotation tracks", "bundle/annotations", lambda p: True),
    ("Short reads (Illumina, GIAB HG008)", "bundle/reads", lambda p: ".illumina." in p.name),
    ("Long reads (PacBio HiFi, GIAB HG008)", "bundle/reads", lambda p: ".hifi." in p.name),
    ("Three platforms around KRAS (Day 3 practical)", "bundle/reads", lambda p: p.name.startswith("mystery.")),
    ("samtools sandbox practice files", "bundle/practice", lambda p: True),
    ("A 1000 Genomes family (Day 2)", "bundle/trio", lambda p: True),
    ("View definitions", "bundle", lambda p: p.name == "views.json"),
]

files, digest = [], hashlib.sha256()
for group, folder, keep in GROUPS:
    base = ROOT / folder
    for path in sorted(p for p in base.iterdir() if p.is_file() and keep(p) and not p.name.startswith(".")):
        rel = path.relative_to(ROOT).as_posix()
        data = path.read_bytes()
        digest.update(rel.encode() + hashlib.sha256(data).digest())
        files.append({"path": rel, "size": len(data), "group": group})

manifest = {
    "version": digest.hexdigest()[:12],
    "total": sum(f["size"] for f in files),
    "files": files,
}
out = ROOT / "bundle" / "manifest.json"
out.write_text(json.dumps(manifest, indent=1) + "\n")
by_group = {}
for f in files:
    by_group[f["group"]] = by_group.get(f["group"], 0) + f["size"]
for group, size in by_group.items():
    print(f"{group:22s} {size / 1e6:7.1f} MB")
print(f"{'total':22s} {manifest['total'] / 1e6:7.1f} MB in {len(files)} files, version {manifest['version']}")
