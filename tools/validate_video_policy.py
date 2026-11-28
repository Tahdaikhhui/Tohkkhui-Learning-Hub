#!/usr/bin/env python3
"""Fail if an active YouTube or video resource lacks a recorded language review."""
import json
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/"site/catalog.json").read_text(encoding="utf-8"))
active=d["resources"]
ids=[r["id"] for r in active]
assert len(ids)==len(set(ids)), "Duplicate active IDs"
assert not set(ids).intersection(d.get("archivedVideoIds",[])), "Archived ID in active catalog"
videos=[r for r in active if any(x in r["url"].lower() for x in ("youtube.com/","youtu.be/")) or any(p["category"]=="YouTube & video" for p in r["placements"])]
for r in videos:
    assert r.get("videoLanguage") in ("English-oriented provider","English audio verified") and r.get("videoReview"), f"Missing language evidence: {r['id']}"
for t in d["tracks"]:
    assert any(any(p["track"]==t["id"] and p["category"]=="YouTube & video" for p in r["placements"]) for r in videos), f"No video coverage: {t['id']}"
print(f"Policy metadata checks passed: {len(videos)} video entries. This does not verify audio.")
