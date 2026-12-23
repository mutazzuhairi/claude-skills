#!/usr/bin/env python3
"""Build the flow page: build.py flow.json screenshots_folder output_folder"""
import html
import json
import re
import sys
from pathlib import Path

from PIL import Image

ICONS = {"start", "ai", "person", "add", "result"}
LABELS = {
    "where": "Where in {system}", "today": "Today", "enlarge": "Enlarge", "close": "Close", "next": "Next",
    "next_step": "Next", "again": "Decide again", "restart": "Start again", "outcome": "What happens",
    "result": "Result", "screenshot": "Screenshot",
}
SCREEN = ("title", "text", "where", "img", "shot", "alt", "status")


def check(flow, shots):
    bad = [f"missing: {k}" for k in ("title", "search", "heading", "intro", "system", "note", "rules_title") if not flow.get(k)]
    for key in ("facts", "rules"):
        rows = flow.get(key) or []
        if not 1 <= len(rows) <= 4 or any(len(row) != 2 for row in rows):
            bad.append(f"{key}: give 1 to 4 pairs of [label, value]")
    if not flow.get("steps"):
        bad.append("steps: add at least one step")
    ids, pictures = set(), {}
    for step in flow.get("steps") or []:
        name = step.get("id", "?")
        if not re.fullmatch(r"[a-z][a-z0-9-]*", name) or name in ids:
            bad.append(f"step {name}: the id must be unique, in small letters, digits and hyphens")
        ids.add(name)
        if not step.get("name"):
            bad.append(f"step {name}: no name")
        if not step.get("stops") or not step.get("outcomes"):
            bad.append(f"step {name}: needs stops and outcomes")
        rows = [(f"{name} stop {i}", row, ("stop", "who")) for i, row in enumerate(step.get("stops") or [], 1)]
        rows += [(f"{name} outcome {i}", row, ("button",)) for i, row in enumerate(step.get("outcomes") or [], 1)]
        for place, row, extra in rows:
            bad += [f"{place}: no {key}" for key in SCREEN + extra if not row.get(key)]
            if not isinstance(row.get("ready"), bool):
                bad.append(f"{place}: ready must be true or false")
            if "stop" in extra and row.get("icon") not in ICONS:
                bad.append(f"{place}: icon must be one of {', '.join(sorted(ICONS))}")
            if len(row.get("text") or "") > 170:
                bad.append(f"{place}: the text is too long, keep it to one or two short sentences")
            img = row.get("img") or ""
            if img and not re.fullmatch(r"[a-z0-9][a-z0-9-]*", img):
                bad.append(f"{place}: img may only have small letters, digits and hyphens")
            if row.get("shot") and not (shots / row["shot"]).is_file():
                bad.append(f"{place}: screenshot not found: {row['shot']}")
            source = (row.get("shot"), tuple(row.get("crop") or ()))
            if pictures.setdefault(img, source) != source:
                bad.append(f"{place}: img {img} is already used for another picture")
    return bad


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    flow = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    shots, out = Path(sys.argv[2]), Path(sys.argv[3])
    bad = check(flow, shots)
    if bad:
        sys.exit("Not built. Fix these first:\n- " + "\n- ".join(bad))

    out.mkdir(parents=True, exist_ok=True)
    for row in (row for step in flow["steps"] for row in step["stops"] + step["outcomes"]):
        target = out / f"{row['img']}.png"
        with Image.open(shots / row["shot"]) as picture:
            picture = picture.convert("RGB")
            if row.get("crop"):
                left, top, right, bottom = row["crop"]
                if not (0 <= left < right <= picture.width and 0 <= top < bottom <= picture.height):
                    sys.exit(f"{row['img']}: the crop is outside the screenshot ({picture.width}x{picture.height})")
                picture = picture.crop(row["crop"])
            picture.quantize(128).save(target, optimize=True)
            row["w"], row["h"] = picture.size
        with Image.open(target) as saved:
            saved.load()  # a full disk leaves a broken file behind
        if row["w"] < 800:
            print(f"warning: {row['img']} is only {row['w']} px wide, its text may be hard to read")
        for key in ("shot", "crop"):
            row.pop(key, None)

    labels = {**LABELS, **(flow.get("labels") or {})}
    labels["where"] = labels["where"].replace("{system}", flow["system"])
    data = json.dumps({"steps": flow["steps"], "labels": labels}, ensure_ascii=False).replace("<", "\\u003c")
    pairs = lambda rows: "".join(f"<div><dt>{html.escape(a)}</dt><dd>{html.escape(b)}</dd></div>" for a, b in rows)
    values = {
        **{key: html.escape(flow[key]) for key in ("title", "search", "heading", "intro", "note", "rules_title")},
        "lang": html.escape(flow.get("lang", "en")), "dir": html.escape(flow.get("dir", "ltr")),
        "close": html.escape(labels["close"]), "screenshot": html.escape(labels["screenshot"]),
        "facts": pairs(flow["facts"]), "rules": pairs(flow["rules"]), "data": data,
    }
    template = (Path(__file__).parent.parent / "assets" / "template.html").read_text(encoding="utf-8")
    page = re.sub(r"\{\{(\w+)\}\}", lambda match: values[match[1]], template)
    (out / "index.html").write_text(page, encoding="utf-8")
    used = {"index.html"} | {f"{row['img']}.png" for step in flow["steps"] for row in step["stops"] + step["outcomes"]}
    print(f"Built {out / 'index.html'} with {len(used) - 1} pictures")
    extra = sorted(path.name for path in out.iterdir() if path.name not in used)
    if extra:
        print("Not used by the page, do not upload:", ", ".join(extra))


if __name__ == "__main__":
    main()
