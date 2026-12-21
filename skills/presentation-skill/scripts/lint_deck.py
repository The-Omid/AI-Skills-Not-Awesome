#!/usr/bin/env python3
"""Deterministic preflight linter for presentation-skill decks.

Checks what can be verified without rendering: JSON and schema shape, theme
contrast, art direction, layout rhythm, text budgets, capacity limits, images,
charts, diagrams, tables, sources, and speaker notes.

Usage:
    python3 lint_deck.py decks/name.deck.json [--json]

Exit code 0 when there are no errors (warnings may remain), 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import re
import struct
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
WORD_RE = re.compile(r"[\w'-]+")

ALLOWED_LAYOUTS = {
    "cover", "statement", "agenda", "section", "bullets", "split", "image",
    "metric", "stats", "chart", "diagram", "table", "columns", "features",
    "bento", "steps", "timeline", "compare", "team", "logos", "gallery",
    "quote", "closing", "poster", "device", "bignumber-story", "mosaic",
    "map", "spotlight-quote",
}
ALLOWED_PACKS = {"keynote", "founder", "swiss", "nightshift", "boardroom", "maison"}
ALLOWED_STYLES = {"glow", "mesh", "grid", "grain", "spotlight", "plain"}
ALLOWED_GRADES = {"none", "duotone", "mono", "warm", "cool", "cinematic", "brand"}
ALLOWED_TONES = {"dark", "light", "accent"}
ALLOWED_CHARTS = {"bar", "hbar", "line", "area", "donut", "stacked", "waterfall", "funnel", "scatter"}
ALLOWED_DIAGRAMS = {"flow", "tree", "cycle", "hub", "pyramid", "matrix"}
ALLOWED_REGIONS = {
    "world", "europe", "north-america", "south-america", "africa", "asia",
    "asia-pacific", "middle-east", "usa",
}
ALLOWED_FONTS = {
    "Inter", "Inter Tight", "Sora", "Archivo", "Archivo Black", "Fraunces",
    "Source Serif 4", "Space Grotesk", "IBM Plex Sans", "JetBrains Mono",
    "DM Sans", "DM Serif Display", "Bricolage Grotesque", "Manrope",
    "Instrument Serif", "Plus Jakarta Sans", "Syne", "Cormorant Garamond",
    "Playfair Display", "Outfit", "Poppins", "Montserrat", "Lora",
    "Unbounded", "Figtree", "Geist",
}
BUILTIN_ICONS = {
    "zap", "shield", "shield-check", "sparkles", "users", "rocket", "chart-line",
    "chart-bar", "chart-pie", "trending-up", "target", "globe", "lock", "cpu",
    "database", "cloud", "code", "terminal", "layers", "puzzle", "clock", "timer",
    "dollar", "wallet", "credit-card", "heart", "star", "lightbulb", "brain", "bot",
    "message", "mail", "phone", "search", "settings", "wrench", "gauge", "leaf",
    "building", "briefcase", "graduation", "cart", "truck", "package", "smartphone",
    "monitor", "workflow", "git-branch", "megaphone", "handshake", "award", "eye",
    "infinity", "check", "map", "calendar", "camera", "file", "server", "network",
    "activity", "badge", "scale", "microscope", "stethoscope", "plane", "car",
    "home", "factory", "flag", "gift", "crown", "flame", "sun", "moon", "compass",
    "anchor", "key", "bell",
}

DENSE = {"bullets", "chart", "table", "features", "steps", "timeline", "compare", "columns", "agenda", "stats"}
TEXT_ONLY = {"bullets", "columns", "compare", "agenda"}
HERO = {
    "statement", "poster", "metric", "bignumber-story", "spotlight-quote",
    "image", "device", "map", "quote", "gallery", "mosaic",
}
NO_NOTES = {"cover", "closing"}
TOPIC_TITLES = {
    "overview", "agenda", "introduction", "conclusion", "summary", "traction",
    "roadmap", "results", "background", "problem", "solution", "q&a", "thanks",
    "thank you", "next steps", "recap", "outline", "contents", "the end",
    "questions",
}
PLACEHOLDER_URL = re.compile(r"^https?://(www\.)?example\.(com|org|net)", re.I)


def _member(value, allowed) -> bool:
    """Membership test that treats unhashable or odd values as not a member."""
    try:
        return value in allowed
    except TypeError:
        return False


class Report:
    def __init__(self, path: str):
        self.path = path
        self.errors: list[dict] = []
        self.warnings: list[dict] = []

    def err(self, slide: int, code: str, msg: str) -> None:
        self.errors.append({"slide": slide, "code": code, "message": msg})

    def warn(self, slide: int, code: str, msg: str) -> None:
        self.warnings.append({"slide": slide, "code": code, "message": msg})

    def ok(self) -> bool:
        return not self.errors


# ---------- colour helpers ----------

def _luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast(a: str, b: str) -> float:
    la, lb = sorted((_luminance(a), _luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# ---------- image helpers ----------

def image_size(path: Path) -> tuple[int, int] | None:
    """Read PNG/JPEG/GIF dimensions without third-party packages."""
    try:
        with path.open("rb") as f:
            head = f.read(32)
            if head[:8] == b"\x89PNG\r\n\x1a\n":
                w, h = struct.unpack(">II", head[16:24])
                return w, h
            if head[:6] in (b"GIF87a", b"GIF89a"):
                w, h = struct.unpack("<HH", head[6:10])
                return w, h
            if head[:2] == b"\xff\xd8":
                f.seek(2)
                while True:
                    marker = f.read(2)
                    if len(marker) < 2 or marker[0] != 0xFF:
                        return None
                    if marker[1] in (0xD8, 0xD9):
                        continue
                    seg_len = struct.unpack(">H", f.read(2))[0]
                    if marker[1] in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                        f.read(1)
                        h, w = struct.unpack(">HH", f.read(4))
                        return w, h
                    f.seek(seg_len - 2, 1)
    except OSError:
        return None
    return None


def check_image(rep: Report, slide_no: int, path_value, field: str, has_alt: bool,
                full_bleed: bool = False, seen: dict | None = None) -> None:
    if not isinstance(path_value, str) or not path_value.strip():
        rep.err(slide_no, "missing-image", f"{field} is empty")
        return
    try:
        p = Path(path_value)
        exists = p.exists()
    except (OSError, ValueError):
        rep.err(slide_no, "broken-image", f"{field} '{path_value}' is not a usable file path")
        return
    if p.is_absolute():
        rep.warn(slide_no, "absolute-image-path", f"{field} '{path_value}' should be workspace-relative")
    if not exists:
        rep.err(slide_no, "broken-image", f"{field} '{path_value}' does not exist")
        return
    if not has_alt:
        rep.err(slide_no, "image-no-alt", f"{field} '{path_value}' has no alt text")
    if seen is not None:
        seen[path_value] = seen.get(path_value, 0) + 1
    if p.suffix.lower() == ".svg":
        try:
            ET.parse(p)
        except ET.ParseError as exc:
            rep.err(slide_no, "broken-image", f"{field} '{path_value}' is not valid SVG: {exc}")
    elif full_bleed:
        dims = image_size(p)
        if dims and dims[0] < 1600:
            rep.warn(slide_no, "image-small", f"{field} '{path_value}' is {dims[0]}px wide; full-bleed images should be at least 1600px")


# ---------- text checks ----------

def check_text(rep: Report, slide_no: int, field: str, text, limit: int,
               code: str = "long-field", severity: str = "warning") -> None:
    if not isinstance(text, str):
        return
    if len(text) > limit:
        fn = rep.err if severity == "error" else rep.warn
        sample = text[:48] + "..." if len(text) > 48 else text
        fn(slide_no, code, f"{field} is {len(text)} chars (limit {limit}): '{sample}'")


def word_count(text: str) -> int:
    return len(WORD_RE.findall(text))


# ---------- theme checks ----------

def check_theme(rep: Report, theme, slides: list) -> None:
    if not isinstance(theme, dict):
        rep.err(0, "no-theme", "theme object is missing")
        return
    color_keys = ["background", "surface", "text", "muted", "accent", "accent2"]
    for k in color_keys:
        v = theme.get(k)
        if not isinstance(v, str) or not HEX_RE.match(v):
            rep.err(0, f"theme-{k}", f"theme.{k} must be a #rrggbb colour (got {v!r})")
    for k in ("font", "heading"):
        if k not in theme:
            rep.warn(0, "theme-font", f"theme.{k} is missing")
        elif theme[k] not in ALLOWED_FONTS:
            rep.warn(0, "theme-font", f"theme.{k} '{theme[k]}' is not in the supported font list")
    if theme.get("style") and not _member(theme["style"], ALLOWED_STYLES):
        rep.err(0, "theme-style", f"theme.style '{theme['style']}' is not one of {sorted(ALLOWED_STYLES)}")
    if theme.get("pack") and not _member(theme["pack"], ALLOWED_PACKS):
        rep.err(0, "theme-pack", f"theme.pack '{theme['pack']}' is not one of {sorted(ALLOWED_PACKS)}")
    if "grade" in theme and not _member(theme["grade"], ALLOWED_GRADES):
        rep.err(0, "grade-unknown", f"theme.grade '{theme['grade']}' is not allowed")

    bg = theme.get("background")
    if isinstance(bg, str) and HEX_RE.match(bg):
        for key, label, hard in (("text", "text", "error"), ("muted", "muted", "error"), ("accent", "accent", "warn")):
            c = theme.get(key)
            if isinstance(c, str) and HEX_RE.match(c):
                ratio = contrast(c, bg)
                if ratio < 4.5:
                    msg = f"theme.{key} on background has contrast {ratio:.2f}:1 (needs 4.5:1)"
                    if key == "accent" and ratio >= 3.0:
                        rep.warn(0, "contrast-accent", msg)
                    else:
                        (rep.err if hard == "error" else rep.warn)(0, f"contrast-{label}", msg)

    art = theme.get("art")
    uses_images = any(
        isinstance(s, dict) and (s.get("image") or s.get("background") or any(
            isinstance(it, dict) and it.get("image")
            for it in (s.get("items") if isinstance(s.get("items"), list) else [])
        ))
        for s in slides
    )
    if art is None:
        if uses_images:
            rep.err(0, "no-art-direction", "theme.art is required before using pictures")
    elif isinstance(art, dict):
        missing = [k for k in ("mood", "palette", "subjects", "avoid", "grade") if not art.get(k)]
        if missing:
            rep.err(0, "art-incomplete", f"theme.art is missing: {', '.join(missing)}")
        if art.get("grade") and not _member(art["grade"], ALLOWED_GRADES):
            rep.err(0, "grade-unknown", f"theme.art.grade '{art['grade']}' is not allowed")
        if art.get("grade"):
            if "grade" not in theme:
                rep.err(0, "grade-unset", f"theme.grade must repeat theme.art.grade ('{art['grade']}')")
            elif theme.get("grade") != art.get("grade"):
                rep.err(0, "grade-mismatch", f"theme.grade '{theme.get('grade')}' does not match theme.art.grade '{art.get('grade')}'")
    else:
        rep.err(0, "art-incomplete", "theme.art must be an object")


# ---------- chart checks ----------

def check_chart(rep: Report, n: int, slide: dict) -> None:
    chart = slide.get("chart")
    if not isinstance(chart, dict):
        rep.err(n, "chart-empty", "chart layout needs a 'chart' object")
        return
    ctype = chart.get("type")
    if not _member(ctype, ALLOWED_CHARTS):
        rep.err(n, "chart-type", f"chart.type '{ctype}' is not one of {sorted(ALLOWED_CHARTS)}")
        return
    labels = chart.get("labels") or []
    series = chart.get("series") or []
    if not isinstance(labels, list) or not isinstance(series, list) or not series:
        rep.err(n, "chart-empty", "chart needs labels and at least one series")
        return
    if not chart.get("unit") and ctype not in ("donut", "funnel", "scatter"):
        rep.warn(n, "chart-unit", "chart.unit is missing")
    label_limit = 34 if ctype == "hbar" else 22
    for lab in labels:
        if isinstance(lab, str) and len(lab) > label_limit:
            rep.warn(n, "long-chart-label", f"category label '{lab}' is {len(lab)} chars (limit {label_limit})")
    if len(labels) > 12:
        rep.warn(n, "chart-dense", f"chart has {len(labels)} categories (about 12 read best)")
    if len(series) > 6:
        rep.warn(n, "chart-dense", f"chart has {len(series)} series (6 is the maximum)")
    if "highlight" in chart:
        h = chart["highlight"]
        if not isinstance(h, int) or not (0 <= h < len(labels)):
            rep.err(n, "chart-highlight", f"chart.highlight {h!r} is outside the category range")
    for s in series:
        if not isinstance(s, dict) or not s.get("name"):
            rep.err(n, "chart-mismatch", "each chart series needs a name")
            continue
        if len(str(s["name"])) > 22:
            rep.warn(n, "long-field", f"chart series name '{s['name']}' is longer than 22 chars")
        if ctype == "scatter":
            pts = s.get("points")
            if not isinstance(pts, list) or not pts:
                rep.err(n, "chart-empty", "scatter series need a non-empty 'points' list of [x, y]")
            elif labels and len(labels) != len(pts):
                rep.err(n, "chart-mismatch", "scatter labels must match the number of points")
        else:
            vals = s.get("values")
            if not isinstance(vals, list) or not vals:
                rep.err(n, "chart-empty", f"series '{s.get('name')}' has no values")
                continue
            if labels and len(vals) != len(labels):
                rep.err(n, "chart-mismatch", f"series '{s.get('name')}' has {len(vals)} values for {len(labels)} labels")
            for v in vals:
                if not isinstance(v, (int, float)):
                    rep.err(n, "chart-mismatch", f"series '{s.get('name')}' contains a non-numeric value {v!r}")
                    break
    if ctype == "donut":
        first = series[0] if isinstance(series[0], dict) else {}
        vals = first.get("values")
        if not isinstance(vals, list) or not (2 <= len(vals) <= 6):
            count = len(vals) if isinstance(vals, list) else 0
            rep.err(n, "donut-slices", f"donut has {count} slices (needs 2 to 6)")
        elif all(isinstance(v, (int, float)) for v in vals):
            total = sum(vals)
            if not (99 <= total <= 101):
                rep.warn(n, "donut-slices", f"donut values sum to {total}, not 100")
    if ctype == "funnel" and isinstance(series[0], dict):
        vals = series[0].get("values")
        if isinstance(vals, list) and all(isinstance(v, (int, float)) for v in vals):
            for a, b in zip(vals, vals[1:]):
                if b > a:
                    rep.err(n, "funnel-order", "funnel values must decrease from step to step")
                    break
    for c in chart.get("callouts") or []:
        if isinstance(c, dict) and c.get("at") is not None and labels and c["at"] not in labels:
            rep.warn(n, "chart-callout", f"callout.at '{c['at']}' does not match a chart label")


# ---------- diagram checks ----------

def check_diagram(rep: Report, n: int, slide: dict) -> None:
    d = slide.get("diagram")
    if not isinstance(d, dict):
        rep.err(n, "no-diagram", "diagram layout needs a 'diagram' object")
        return
    kind = d.get("kind")
    if not _member(kind, ALLOWED_DIAGRAMS):
        rep.err(n, "no-diagram", f"diagram.kind '{kind}' is not one of {sorted(ALLOWED_DIAGRAMS)}")
        return
    nodes = d.get("nodes") or []
    if not isinstance(nodes, list) or not nodes:
        rep.err(n, "no-diagram", "diagram needs a non-empty 'nodes' list")
        return
    limits = {"flow": 8, "tree": 12, "cycle": 7, "hub": 9, "pyramid": 5, "matrix": 4}
    if len(nodes) > limits[kind]:
        rep.err(n, "diagram-crowded", f"{kind} diagram has {len(nodes)} nodes (limit {limits[kind]})")
    if kind == "matrix" and len(nodes) != 4:
        rep.err(n, "diagram-crowded", "matrix diagram needs exactly 4 nodes")
    ids = []
    hub_body_limit = 75 if len(nodes) <= 7 else 60
    for node in nodes:
        if not isinstance(node, dict):
            rep.err(n, "diagram-label", "each diagram node must be an object")
            continue
        nid = node.get("id")
        if not nid:
            rep.err(n, "diagram-label", "diagram node is missing an id")
        elif nid in ids:
            rep.err(n, "diagram-edges", f"duplicate diagram node id '{nid}'")
        ids.append(nid)
        label = node.get("label")
        if not isinstance(label, str) or not label.strip():
            rep.err(n, "diagram-label", f"diagram node '{nid}' has no label")
        elif len(label) > 36:
            rep.warn(n, "diagram-label", f"node '{nid}' label is {len(label)} chars; keep it to 2–4 words")
        body = node.get("body")
        if kind == "hub" and isinstance(body, str) and len(body) > hub_body_limit:
            rep.warn(n, "long-field", f"hub spoke '{node.get('label')}' body is {len(body)} chars (limit {hub_body_limit})")
        icon = node.get("icon")
        if isinstance(icon, str) and icon and "/" not in icon and "." not in icon and icon not in BUILTIN_ICONS:
            rep.warn(n, "diagram-icon", f"unknown icon '{icon}' on node '{nid}'")
    edges = d.get("edges") or []
    if kind == "tree" and not edges:
        rep.err(n, "diagram-edges", "tree diagram needs edges from parents to children")
    for e in edges:
        if not isinstance(e, dict):
            rep.err(n, "diagram-edges", "each diagram edge must be an object")
            continue
        if e.get("from") not in ids or e.get("to") not in ids:
            rep.err(n, "diagram-edges", f"edge {e.get('from')!r}->{e.get('to')!r} references a missing node id")
    if "highlight" in d and d["highlight"] not in ids:
        rep.err(n, "diagram-highlight", f"diagram.highlight '{d['highlight']}' is not a node id")
    if kind == "matrix" and not isinstance(d.get("axes"), dict):
        rep.warn(n, "diagram-label", "matrix diagram should define 'axes': {'x': '...', 'y': '...'}")


# ---------- layout checks ----------

def check_bullets(rep: Report, n: int, items, field: str = "bullets") -> None:
    if not isinstance(items, list):
        rep.err(n, "over-capacity", f"{field} must be a list")
        return
    if len(items) > 6:
        rep.err(n, "over-capacity", f"{field} has {len(items)} items (maximum 6)")
    limit = 160 if len(items) <= 4 else 90
    for i, b in enumerate(items):
        check_text(rep, n, f"{field}[{i}]", b, limit, "long-bullet")


def check_slide(rep: Report, idx: int, slide: dict, seen_images: dict) -> None:
    n = idx + 1
    if not isinstance(slide, dict):
        rep.err(n, "bad-slide", "slide must be an object")
        return
    layout = slide.get("layout")
    if not isinstance(layout, str) or layout not in ALLOWED_LAYOUTS:
        rep.err(n, "bad-layout", f"unknown layout {layout!r}")
        return
    if "tone" in slide and not _member(slide["tone"], ALLOWED_TONES):
        rep.err(n, "bad-tone", f"tone '{slide['tone']}' must be dark, light, or accent")

    title = slide.get("title")

    # titles
    if layout not in {"quote", "spotlight-quote", "closing"}:
        if not isinstance(title, str) or not title.strip():
            rep.err(n, "missing-title", f"{layout} slide needs a title")
        else:
            if layout in {"cover", "statement"}:
                check_text(rep, n, "title", title, 60, "long-field")
            elif layout == "poster":
                check_text(rep, n, "title", title, 40, "long-field")
            else:
                title_words = re.findall(r"\S+", title)
                if len(title) > 90:
                    rep.err(n, "long-title", f"title is {len(title)} chars; keep it under about 70")
                elif len(title_words) > 12:
                    rep.warn(n, "wordy-title", f"title has {len(title_words)} words; aim for under 9")
            if layout not in {"cover", "closing", "section", "agenda", "poster"}:
                low = title.strip().lower().rstrip(".!?")
                words = WORD_RE.findall(low)
                if low in TOPIC_TITLES or len(words) <= 1:
                    rep.warn(n, "topic-title", f"title '{title}' names a topic; rewrite it as a takeaway")

    # speaker notes
    notes = slide.get("notes")
    if layout not in NO_NOTES:
        if not isinstance(notes, str) or not notes.strip():
            rep.err(n, "no-notes", f"missing speaker notes on {layout} slide")
        else:
            wc = word_count(notes)
            if wc < 45:
                rep.warn(n, "short-notes", f"notes are {wc} words; aim for 60–120 spoken words")
            elif wc > 160:
                rep.warn(n, "long-notes", f"notes are {wc} words; aim for 60–120 spoken words")
    elif isinstance(notes, str) and word_count(notes) > 160:
        rep.warn(n, "long-notes", "notes are long for a framing slide")

    # images on the slide and in items
    full_bleed = layout == "image" or bool(slide.get("background"))
    if slide.get("image"):
        check_image(rep, n, slide["image"], "image", bool(slide.get("alt")), full_bleed, seen_images)
        if not slide.get("imageWhy") and layout in {"split", "image"}:
            rep.warn(n, "image-no-why", "image has no imageWhy; say what it adds")
    if slide.get("background"):
        check_image(rep, n, slide["background"], "background", bool(slide.get("alt")), True, seen_images)

    items = slide.get("items") if isinstance(slide.get("items"), list) else []
    for j, it in enumerate(items):
        if isinstance(it, dict) and it.get("image"):
            check_image(rep, n, it["image"], f"items[{j}].image", bool(it.get("alt")), False, seen_images)
        if isinstance(it, dict) and it.get("icon") and isinstance(it["icon"], str):
            ic = it["icon"]
            if "/" not in ic and "." not in ic and ic not in BUILTIN_ICONS:
                rep.warn(n, "unknown-icon", f"items[{j}].icon '{ic}' is not a built-in icon and not a path")

    # layout-specific rules
    if layout == "bullets":
        check_bullets(rep, n, slide.get("bullets", []))
    elif layout == "agenda":
        check_bullets(rep, n, slide.get("bullets", []), "agenda bullets")
    elif layout == "columns":
        cols = slide.get("columns") or []
        if not isinstance(cols, list) or len(cols) not in (3, 4):
            count = len(cols) if isinstance(cols, list) else 0
            rep.err(n, "over-capacity", f"columns needs 3 or 4 columns (got {count})")
        else:
            limit = 210 if len(cols) == 3 else 120
            for i, c in enumerate(cols):
                if not isinstance(c, dict):
                    rep.err(n, "bad-slide", "each column must be an object")
                    continue
                check_text(rep, n, f"columns[{i}].title", c.get("title", ""), 60)
                check_text(rep, n, f"columns[{i}].body", c.get("body", ""), limit, "long-body")
    elif layout == "features":
        cnt = len(items)
        if cnt not in (3, 4, 6):
            rep.err(n, "over-capacity", f"features needs 3, 4, or 6 items (got {cnt})")
        limit = {3: 180, 4: 105, 6: 80}.get(cnt, 80)
        for i, it in enumerate(items):
            if isinstance(it, dict):
                check_text(rep, n, f"items[{i}].body", it.get("body", ""), limit, "long-body")
    elif layout == "steps":
        cnt = len(items)
        if not (3 <= cnt <= 5):
            rep.err(n, "over-capacity", f"steps needs 3 to 5 items (got {cnt})")
        limit = 160 if cnt == 4 else 105
        for i, it in enumerate(items):
            if isinstance(it, dict):
                check_text(rep, n, f"items[{i}].body", it.get("body", ""), limit, "long-body")
    elif layout == "timeline":
        cnt = len(items)
        if not (3 <= cnt <= 6):
            rep.err(n, "over-capacity", f"timeline needs 3 to 6 entries (got {cnt})")
        limit = 180 if cnt == 3 else 120
        for i, it in enumerate(items):
            if isinstance(it, dict):
                check_text(rep, n, f"items[{i}].body", it.get("body", ""), limit, "long-body")
    elif layout in {"metric", "stats"}:
        stats = slide.get("stats") or []
        if not isinstance(stats, list):
            rep.err(n, "over-capacity", "stats must be a list")
            stats = []
        if not (1 <= len(stats) <= 6):
            rep.err(n, "over-capacity", f"{layout} needs 1 to 6 stats (got {len(stats)})")
        limit = 130 if len(stats) <= 4 else 90
        for i, st in enumerate(stats):
            if isinstance(st, dict):
                if not st.get("value"):
                    rep.err(n, "missing-stat", f"stats[{i}] has no value")
                check_text(rep, n, f"stats[{i}].label", st.get("label", ""), limit, "long-field")
        if layout == "metric":
            check_text(rep, n, "title", title or "", 160, "long-field", "error")
    elif layout == "compare":
        its = slide.get("items") or []
        if not isinstance(its, list) or len(its) != 2:
            rep.err(n, "over-capacity", "compare needs exactly 2 items")
        for i, it in enumerate(its):
            if isinstance(it, dict):
                for j, p in enumerate(it.get("points") or []):
                    check_text(rep, n, f"items[{i}].points[{j}]", p, 45, "long-bullet")
    elif layout == "team":
        cnt = len(items)
        if cnt > 6:
            rep.err(n, "over-capacity", f"team supports up to 6 people (got {cnt})")
        limit = 130 if cnt <= 4 else 65
        for i, it in enumerate(items):
            if isinstance(it, dict):
                check_text(rep, n, f"items[{i}].body", it.get("body", ""), limit, "long-field")
    elif layout == "bento":
        if len(items) > 5:
            rep.err(n, "over-capacity", f"bento holds one lead tile plus up to four small tiles (got {len(items)})")
        for i, it in enumerate(items):
            if not isinstance(it, dict):
                continue
            if i == 0:
                if it.get("value") is not None:
                    check_text(rep, n, "lead value", str(it["value"]), 5, "long-field")
            else:
                check_text(rep, n, f"items[{i}].body", it.get("body", ""), 110, "long-body")
    elif layout == "table":
        tbl = slide.get("table")
        if not isinstance(tbl, dict):
            rep.err(n, "table-shape", "table layout needs a 'table' object")
            tbl = {}
        cols = tbl.get("columns") or []
        rows = tbl.get("rows") or []
        if not isinstance(cols, list) or not (1 <= len(cols) <= 6):
            count = len(cols) if isinstance(cols, list) else 0
            rep.err(n, "over-capacity", f"table needs 1 to 6 columns (got {count})")
        if not isinstance(rows, list) or len(rows) > 8:
            count = len(rows) if isinstance(rows, list) else 0
            rep.err(n, "over-capacity", f"table supports up to 8 rows (got {count})")
        for i, row in enumerate(rows):
            if not isinstance(row, list) or len(row) != len(cols):
                rlen = len(row) if isinstance(row, list) else 0
                rep.err(n, "table-shape", f"table row {i + 1} has {rlen} cells for {len(cols)} columns")
        if "highlight" in tbl and not (isinstance(tbl["highlight"], int) and 0 <= tbl["highlight"] < len(cols)):
            rep.err(n, "table-highlight", "table.highlight must be a valid column index")
    elif layout == "chart":
        check_chart(rep, n, slide)
    elif layout == "diagram":
        check_diagram(rep, n, slide)
    elif layout == "map":
        mp = slide.get("map")
        if not isinstance(mp, dict):
            rep.err(n, "map-region", "map layout needs a 'map' object")
            mp = {}
        if not _member(mp.get("region"), ALLOWED_REGIONS):
            rep.err(n, "map-region", f"map.region '{mp.get('region')}' is not allowed")
        pts = mp.get("points") or []
        labelled = [p for p in pts if isinstance(p, dict) and p.get("label")]
        if len(labelled) > 8:
            rep.warn(n, "map", f"map has {len(labelled)} labelled points (maximum 8)")
    elif layout == "spotlight-quote":
        check_text(rep, n, "quote", slide.get("quote", ""), 320, "long-field")
    elif layout == "bignumber-story":
        story = slide.get("story") or {}
        if not isinstance(story, dict) or not story.get("value"):
            rep.err(n, "missing-stat", "bignumber-story needs story.value")
        else:
            check_text(rep, n, "story.label", story.get("label", ""), 160, "long-field")
            check_text(rep, n, "story.proof", story.get("proof", ""), 160, "long-field")
    elif layout == "closing":
        if not slide.get("title"):
            rep.err(n, "closing-no-ask", "closing needs a title with the next step")
        if not slide.get("subtitle"):
            rep.warn(n, "closing-no-ask", "closing should give one concrete next step or link in subtitle")
    elif layout == "split":
        if not slide.get("image"):
            rep.warn(n, "missing-image", "split works best with an image")
        if not (slide.get("body") or slide.get("bullets")):
            rep.warn(n, "empty-area", "split has neither body nor bullets")

    # sources for numeric layouts
    if layout in {"chart", "stats", "metric", "bignumber-story"}:
        sources = slide.get("sources")
        own = slide.get("ownData") is True
        label_text = ((title or "") + " " + (notes or "")).lower()
        illustrative = "illustrat" in label_text or "example" in label_text
        if not sources and not own and not illustrative:
            rep.err(n, "no-sources", f"{layout} slide presents numbers without sources, ownData:true, or an illustrative label")
        elif isinstance(sources, list):
            for si, src in enumerate(sources):
                if not isinstance(src, dict) or not src.get("title"):
                    rep.err(n, "bad-source", f"sources[{si}] needs a title")
                elif src.get("url") and PLACEHOLDER_URL.match(str(src["url"])):
                    rep.warn(n, "bad-source", f"sources[{si}] uses a placeholder URL")
        elif sources is not None and not isinstance(sources, list):
            rep.err(n, "bad-source", "sources must be a list of {title, url} objects")


# ---------- deck checks ----------

def check_deck(deck, path: str) -> Report:
    rep = Report(path)
    if not path.endswith(".deck.json"):
        rep.warn(0, "file-suffix", "deck files must end in .deck.json to open as slides")
    if not isinstance(deck, dict):
        rep.err(0, "bad-root", "root must be a JSON object")
        return rep
    if deck.get("version") != 1:
        rep.err(0, "bad-version", f"version must be 1 (got {deck.get('version')!r})")
    if not isinstance(deck.get("title"), str) or not deck["title"].strip():
        rep.err(0, "missing-title", "root title is missing")
    slides = deck.get("slides")
    if not isinstance(slides, list) or not slides:
        rep.err(0, "no-slides", "slides must be a non-empty list")
        return rep

    check_theme(rep, deck.get("theme"), slides)
    theme = deck.get("theme") if isinstance(deck.get("theme"), dict) else {}

    seen_images: dict[str, int] = {}
    titles: dict[str, int] = {}
    for i, slide in enumerate(slides):
        check_slide(rep, i, slide, seen_images)
        if isinstance(slide, dict):
            t = slide.get("title")
            if isinstance(t, str) and t.strip():
                key = t.strip().lower()
                if key in titles and slide.get("layout") != "section":
                    rep.warn(i + 1, "duplicate-title", f"title repeats slide {titles[key]}: '{t}'")
                titles.setdefault(key, i + 1)

    # layout rhythm
    layouts = [(s.get("layout") if isinstance(s.get("layout"), str) else None) if isinstance(s, dict) else None for s in slides]
    if layouts[0] != "cover":
        rep.err(1, "no-cover", "the deck must start with a cover slide")
    if layouts[-1] != "closing":
        rep.err(len(slides), "no-closing", "the deck must end with a closing slide")
    for i in range(1, len(layouts)):
        if layouts[i] == layouts[i - 1]:
            rep.err(i + 1, "repeat-layout", f"layout '{layouts[i]}' repeats from the previous slide")
    distinct = len(set(layouts))
    if len(slides) >= 10 and distinct < 6:
        rep.err(0, "monotone", f"deck uses {distinct} layouts; use at least 6 distinct layouts in a 10+ slide deck")

    # dense runs and text runs
    dense_run = 0
    text_run = 0
    for i, lay in enumerate(layouts):
        dense_run = dense_run + 1 if lay in DENSE else 0
        if dense_run == 3:
            rep.err(i + 1, "no-breather", "three dense slides in a row; insert a statement, image, metric, or quote")
        text_run = text_run + 1 if lay in TEXT_ONLY else 0
        if text_run == 3:
            rep.err(i + 1, "text-run", "three text-only slides in a row; use a chart, diagram, number, or picture")
        if isinstance(slides[i], dict) and "background" in slides[i]:
            dense_run = 0
            text_run = 0

    # hero cadence
    no_hero = 0
    for i, s in enumerate(slides):
        if not isinstance(s, dict):
            continue
        s_layout = s.get("layout") if isinstance(s.get("layout"), str) else None
        is_hero = s_layout in HERO or bool(s.get("background")) or s.get("tone") == "accent"
        if is_hero:
            no_hero = 0
        else:
            no_hero += 1
            if no_hero >= 5:
                rep.err(i + 1, "no-hero", "five slides in a row without a hero moment")
                no_hero = 0

    # tone balance for pack decks
    if theme.get("pack") and len(slides) >= 8:
        bg = theme.get("background", "#000000")
        if isinstance(bg, str) and HEX_RE.match(bg):
            base_dark = _luminance(bg) < 0.4
        else:
            base_dark = True
        opposite = 0
        for s in slides:
            if not isinstance(s, dict):
                continue
            tone = s.get("tone")
            if tone == "light" and base_dark:
                opposite += 1
            elif tone == "dark" and not base_dark:
                opposite += 1
        if opposite < 2:
            rep.warn(0, "art-flat-tone", f"only {opposite} slide(s) flip the tone; pack decks of 8+ slides need at least 2")

    # image reuse
    for img, count in seen_images.items():
        if count > 2:
            rep.err(0, "image-reused", f"image '{img}' is used on {count} slides (maximum 2)")

    return rep


def print_human(rep: Report) -> None:
    for e in rep.errors:
        where = "deck" if e["slide"] == 0 else f"slide {e['slide']}"
        print(f"ERROR  [{e['code']}] {where}: {e['message']}")
    for w in rep.warnings:
        where = "deck" if w["slide"] == 0 else f"slide {w['slide']}"
        print(f"WARN   [{w['code']}] {where}: {w['message']}")
    status = "PASS" if rep.ok() else "FAIL"
    print(f"{status}: {rep.path} — {len(rep.errors)} error(s), {len(rep.warnings)} warning(s)")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Preflight linter for presentation-skill .deck.json files.")
    parser.add_argument("paths", nargs="+", help="deck JSON file(s) to lint")
    parser.add_argument("--json", action="store_true", help="emit JSON report")
    args = parser.parse_args(argv)

    all_ok = True
    reports = []
    for path in args.paths:
        try:
            with open(path, "r", encoding="utf-8") as f:
                deck = json.load(f)
        except FileNotFoundError:
            rep = Report(path)
            rep.err(0, "missing-file", f"file not found: {path}")
            reports.append(rep)
            all_ok = False
            continue
        except json.JSONDecodeError as exc:
            rep = Report(path)
            rep.err(0, "bad-json", f"invalid JSON: {exc}")
            reports.append(rep)
            all_ok = False
            continue
        try:
            rep = check_deck(deck, path)
        except Exception as exc:  # never crash on hostile deck shapes; report and exit 1
            rep = Report(path)
            rep.err(0, "internal-error", f"could not finish linting deck shape: {type(exc).__name__}: {exc}")
        reports.append(rep)
        all_ok = all_ok and rep.ok()

    if args.json:
        print(json.dumps({
            "ok": all_ok,
            "reports": [
                {"path": r.path, "errors": r.errors, "warnings": r.warnings}
                for r in reports
            ],
        }, indent=2))
    else:
        for r in reports:
            print_human(r)
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
