# Deck JSON Schema Reference

The presentation screen reads `decks/<name>.deck.json`. Everything below is the contract the renderer and the design critic check.

## 1. File and Root

- Path: `decks/<slug>.deck.json` — the `.deck.json` suffix is required to open as slides.
- Encoding: UTF-8 JSON, no comments, no trailing commas. Validate before rendering.
- Root object:

```json
{
  "version": 1,
  "title": "How a CPU Cache Makes Code Fast",
  "theme": { "...": "see section 2" },
  "slides": [ { "layout": "cover", "...": "..." } ]
}
```

Only `version`, `title`, `theme`, and `slides` are read at the root. `version` must be `1`. `slides` must be non-empty.

## 2. Theme

```json
{
  "background": "#0A0D18",
  "surface": "#121728",
  "text": "#F5F1E6",
  "muted": "#A3A9BD",
  "accent": "#F6C453",
  "accent2": "#6CB4EE",
  "font": "Inter",
  "heading": "Sora",
  "style": "spotlight",
  "pack": "keynote",
  "grade": "cinematic",
  "art": {
    "mood": "luminous, precise, calm",
    "palette": "deep navy black, warm gold light, cool blue shadow",
    "subjects": "glowing vectors, geometric constructions, chassis-like grids",
    "avoid": "stock people, offices, clip-art",
    "grade": "cinematic"
  }
}
```

| Field | Values / meaning |
|---|---|
| `background`, `surface`, `text`, `muted`, `accent`, `accent2` | `#rrggbb` hex colours. Use a palette from `references/channel-styles.md` unchanged. |
| `font` | Body font: Inter, Inter Tight, Sora, Archivo, Archivo Black, Fraunces, Source Serif 4, Space Grotesk, IBM Plex Sans, JetBrains Mono, DM Sans, DM Serif Display, Bricolage Grotesque, Manrope, Instrument Serif, Plus Jakarta Sans, Syne, Cormorant Garamond, Playfair Display, Outfit, Poppins, Montserrat, Lora, Unbounded, Figtree, Geist. |
| `heading` | Heading font, from the same list. |
| `style` | Backdrop: `glow`, `mesh`, `grid`, `grain`, `spotlight`, or `plain`. |
| `pack` | Optional layout system: `keynote`, `founder`, `swiss`, `nightshift`, `boardroom`, `maison`. Omit for non-pack styles. |
| `grade` | Photo finish for the whole deck: `none`, `duotone`, `mono`, `warm`, `cool`, `cinematic`, `brand`. Must equal `art.grade`. |
| `art` | Art direction: `mood`, `palette`, `subjects`, `avoid`, `grade`. Required before any picture. |
| `logo`, `logoAlt` | Optional brand logo path for light/dark backgrounds. Never use a channel's logo. |
| `artCheck` | Leave unset. Set `"off"` only when the user explicitly asked for no photos or a plain corporate deck. |
| `texture` | Optional background image path behind every slide. |

Contrast target: `text` and `muted` on `background` ≥ 4.5:1; `accent` on `background` ≥ 4.5:1 preferred (never below 3:1 for large labels). All palettes in `references/channel-styles.md` already pass.

## 3. Common Slide Fields

Any slide may add:

| Field | Meaning |
|---|---|
| `layout` | Required. One of the layouts in section 4. |
| `tone` | `dark`, `light`, or `accent` — flips the palette for this slide. Use accent at most once. |
| `kicker` | Small label above the title (topic or section number). |
| `notes` | Speaker notes, 60–120 spoken words. Required on every content slide. |
| `sources` | `[{"title": "...", "url": "https://..."}]`, numbered per slide; cite as `[1]`, `[2]` in text. |
| `ownData` | `true` when the numbers are the presenter's own (no source asked). |
| `background` | Full-bleed image behind cover, statement, section, metric, or closing. Text over it turns light and gets its own shade automatically. |
| `imageFocus` | `[x, y]` percent (0–100) of the subject in the main image, so crops keep it. |
| `imageTreatment` | `darken`, `mono`, `duotone` (in theme colours), or `blur`. Rarely needed — text gets a shade by itself. |
| `alt` | What the picture shows, in a few words. Required whenever a slide has an image. |
| `imageWhy` | Why the picture is on this slide (when not obvious). |
| `credit` | Photo credit line for Wikimedia/CC images. |

Never invent a source or a statistic. For illustrative teaching data, say "illustrative example" in the title or notes and do not attach a fake source.

## 4. Layout Catalog

Limits in parentheses are the safe character counts that fit in every pack. When a field exceeds its limit, the renderer wraps, shrinks only that text, or cuts it; `deck_check` reports `long-field`, `text-shrunk`, or `text-cut`.

### Opening and framing

```json
{"layout":"cover","kicker":"Deep dive · 12 min","title":"Why your code is slow when it fits in RAM","subtitle":"A cache story in five memory levels","image":"public/generated/cache-cover.jpg","alt":"glowing cache lines over a dark chip"}
```
Title 60 chars. With no image, use a short title set large (a strong type cover). First slide must be `cover`.

```json
{"layout":"statement","kicker":"The big idea","title":"A cache miss costs about 200 CPU cycles","highlight":"200 CPU cycles","body":"That is long enough to run hundreds of instructions.","background":"public/generated/memory-hall.jpg","alt":"..."}
```
Title 60 chars. `highlight` is a substring of `title` to colour with the accent.

```json
{"layout":"agenda","title":"Three questions, one answer","bullets":["Why does memory feel instant?","Where does the 200-cycle penalty come from?","How do you write cache-friendly code?"]}
```
3–6 bullets, each under 90 chars.

```json
{"layout":"section","kicker":"02","title":"The memory hierarchy","subtitle":"Registers to DRAM in five steps"}
```
Section slides start each chapter in decks over 14 slides. Kickers `"01"`, `"02"` become giant outlined numbers on nightshift.

```json
{"layout":"poster","kicker":"Remember this","title":"Speed is proximity","highlight":"proximity","posterStyle":"filled","subtitle":"Fast code keeps what it needs close."}
```
`posterStyle`: `filled`, `outline`, or `photo` (needs a bright, contrasty `image`). Title 1–5 words. Use once or twice at the turn of the story.

```json
{"layout":"closing","title":"Write your next loop cache-first","subtitle":"Source, slides and benchmarks: github.com/your-handle/cache-talk"}
```
One clear next step and where to find more. Last slide must be `closing`.

### Explanatory and list layouts

```json
{"layout":"bullets","kicker":"Rules of thumb","title":"Four habits keep data in cache","bullets":["Iterate in memory order, not column order","Keep hot working sets under one megabyte","Pack related fields into one struct","Prefetch one step ahead only when measured"]}
```
Max 6 bullets. Up to 4 bullets: 160 chars each. 5–6 bullets: 90 chars each.

```json
{"layout":"split","title":"Modern CPUs hide memory behind layers","body":"Each level trades size for speed, and the gap between them is where performance lives.","bullets":["L1: about 32 KB, 4 cycles","L3: megabytes, 40 cycles","DRAM: gigabytes, 200+ cycles"],"image":"public/stock/chip-die.jpg","imageSide":"right","alt":"silicon die macro","imageFocus":[60,45]}
```
Use `imageSide`: `right` or `left`. `body` and `bullets` are both optional; include at least one plus the image.

```json
{"layout":"image","title":"The gap grew faster than the cores","caption":"From the CPU to main memory, 1980–2024","image":"public/stock/memory-chip.jpg","imageTreatment":"darken","credit":"Photo by Name, CC BY-SA 4.0 (Wikimedia Commons)","alt":"macro of a DRAM module"}
```
Full-bleed picture with the title over it. Prefer images ≥ 1600 px wide for full-bleed.

```json
{"layout":"metric","kicker":"Result","title":"One cache line change cut p99 latency by 63%","stats":[{"value":"63%","label":"lower p99 latency after aligning the hot struct to 64 bytes"},{"value":"1.4x","label":"throughput on the same hardware"}],"body":"Measured over 10 million requests.","ownData":true}
```
Metric title 160 chars. A single stat is drawn huge. Up to 4 stats (2×2 layout) or 6.

```json
{"layout":"stats","title":"The hierarchy in four numbers","stats":[{"value":"1 ns","label":"L1 cache hit"},{"value":"4 ns","label":"L2 hit"},{"value":"12 ns","label":"L3 hit"},{"value":"80 ns","label":"DRAM access"}]}
```
3–6 stats; label 130 chars up to 4 stats, 90 chars for 6.

```json
{"layout":"bignumber-story","title":"The cache fills in blocks, not bytes","story":{"value":"64","label":"bytes in one cache line","before":{"value":1,"label":"byte requested"},"after":{"value":64,"label":"bytes fetched from RAM"},"proof":"Every miss pulls the next 63 bytes with it — which is why sequential access is fast."}}
```
`label` and `proof` 160 chars each (under 90 reads best). Optional `"spark":[1,1.4,2.2]` draws a trend line.

```json
{"layout":"columns","title":"Two forces shape every cache","columns":[{"title":"Temporal locality","body":"The same byte is used again soon, so keep it near the core."},{"title":"Spatial locality","body":"Neighbouring bytes are used together, so fetch whole lines."},{"title":"Trade-off","body":"Bigger lines help streams and hurt random access."}]}
```
3–4 columns. Body 210 chars (3 columns) or 120 chars (4).

```json
{"layout":"features","title":"Four habits that keep data close","items":[{"icon":"layers","title":"Memory-order loops","body":"Walk arrays in the order they sit in memory so each cache line is used fully.","image":"public/stock/code-screen.jpg","alt":"code on a monitor","focus":[50,50]},{"icon":"gauge","title":"Small hot sets","body":"Keep the inner loop working set inside L1 or L2."},{"icon":"package","title":"Compact structs","body":"Pack fields used together into one 64-byte-friendly object."},{"icon":"eye","title":"Measure first","body":"Profile cache misses before rewriting data structures."}]}
```
3, 4, or 6 cards. Body 180 (3), 105 (4), 80 (6). Photo cards take `image`, `focus`, `alt`.

```json
{"layout":"steps","title":"How one load travels to memory","items":[{"tag":"1 cycle","title":"L1 lookup","body":"The core checks the nearest cache first."},{"tag":"4 cycles","title":"L2 and L3","body":"Misses fall through larger, slower shared caches."},{"tag":"200 cycles","title":"DRAM","body":"The request leaves the chip and a full 64-byte line returns."}]}
```
3–5 steps (4 steps may set two-by-two when a body passes 64 chars). Body 105 chars (3 or 5 steps), 160 (4). Items accept `image`, `focus`, `alt` for photo cards.

```json
{"layout":"timeline","title":"Memory speed fell behind compute for 40 years","items":[{"tag":"1980","title":"Cores and DRAM in step","body":"A load took about one cycle; no cache was needed."},{"tag":"1995","title":"The gap opens","body":"CPU clocks outpace DRAM, so on-chip caches become mandatory."},{"tag":"2010","title":"Memory-bound software","body":"Data layout decides speed in games, databases, and ML."},{"tag":"2024","title":"Caches become architecture","body":"HBM, chiplets, and software-managed scratchpads."}]}
```
3–6 entries. Body 180 chars (3), 120 chars (4–6). `tag` is the date or era.

```json
{"layout":"compare","title":"Two array walks, two very different speeds","items":[{"title":"Row-major walk","tag":"Cache-friendly","points":["Reads every byte of each line","Predictable hardware prefetch","Faster by 4–10x on large matrices"]},{"title":"Column-major walk","points":["Uses 8 of 64 bytes per line","Thrash on large matrices","Prefetcher cannot help"]}]}
```
Exactly two items; each point ≤ 45 chars, 3–5 points.

```json
{"layout":"table","title":"Cache levels trade size for latency","table":{"columns":["Level","Typical size","Latency","Scope"],"rows":[["L1","32 KB","~4 cycles","Per core"],["L2","256 KB","~12 cycles","Per core"],["L3","8–32 MB","~40 cycles","Shared"],["DRAM","16–64 GB","~200 cycles","System"]],"highlight":3}}
```
Up to 6 columns and 8 rows. Short cells: numbers, yes/no, two or three words. `highlight` is the index of the column to emphasise; keep the key facts in the first column.

```json
{"layout":"quote","quote":"Hardware is what makes software fast; software is what makes hardware useful.","author":"A folk saying"}
```
Short pull-quote, one idea. For a portrait, use `spotlight-quote` below.

```json
{"layout":"spotlight-quote","quote":"Programs are abstractions over a machine that lies about being fast.","author":"Name","subtitle":"Role, Affiliation","image":"public/stock/portrait.jpg","alt":"headshot"}
```
Quote ≤ 320 chars. Without a portrait the renderer draws initials.

```json
{"layout":"team","title":"Who built this benchmark","items":[{"title":"Ada","body":"Systems engineer","image":"public/stock/ada.jpg","focus":[50,30],"alt":"portrait"}]}
```
Up to 4 people (line 130 chars) or 6 (65 chars). Monogram tiles appear without photos.

```json
{"layout":"logos","title":"Built on","items":[{"title":"Linux","image":"public/icons/logos-linux.svg"}]}
{"layout":"gallery","title":"Places where caches matter","items":[{"title":"Data centre rack","image":"public/stock/rack.jpg","alt":"server rack"}]}
```

```json
{"layout":"mosaic","kicker":"From the lab","title":"Memory is physical","body":"Wires, distances, and cooling decide what is close.","items":[{"image":"public/stock/board.jpg","focus":[50,40],"title":"Breadboard memory","alt":"breadboard with chips"},{"image":"public/stock/ram.jpg","alt":"RAM sticks"},{"image":"public/stock/datacenter.jpg","alt":"server aisle"}]}
```
3–5 photos from one visual world.

```json
{"layout":"device","title":"Open the profiler and watch the cache counters","body":"The visualiser shows the same loop at two strides.","image":"shots/profiler.png","device":{"kind":"browser","url":"perf.example.dev/cache"},"alt":"perf panel screenshot"}
```
`device.kind`: `browser`, `laptop`, `phone`, or `tablet`. Real screenshots only. Two or three `items:[{"image":"..."}]` fan out for a group of screens. Replace `perf.example.dev` with a real URL or omit the URL on offline screenshots.

```json
{"layout":"map","title":"Where the big three foundries sit","map":{"region":"asia-pacific","points":[{"lat":24.8,"lon":120.9,"label":"Hsinchu","value":"TSMC HQ","highlight":true},{"lat":35.7,"lon":139.7,"label":"Tokyo","value":"Rapidus"}],"arcs":[[0,1]]}}
```
`region`: world, europe, north-america, south-america, africa, asia, asia-pacific, middle-east, usa. At most 8 labelled places. Use for geography when "where" is the point.

## 5. Charts

```json
{"layout":"chart","title":"Latency grows 80x from L1 to DRAM","body":"Cache levels hide most of the gap from well-behaved code. [1]","chart":{"type":"bar","labels":["L1","L2","L3","DRAM"],"series":[{"name":"Latency","values":[1,4,12,80]}],"unit":"ns","highlight":3,"callouts":[{"at":"DRAM","text":"80 ns is roughly 200 cycles"}]},"sources":[{"title":"Patterson & Hennessy, Computer Organization and Design, 5th ed., memory hierarchy chapter"}]}
```

| Type | Use for | Key fields |
|---|---|---|
| `bar` | Comparing ≤ 8 categories | labels, series, unit, highlight |
| `hbar` | Ranked lists or long labels (≤ 10) | labels ≤ 34 chars, series sorted largest first |
| `line` | Change over time, many periods | labels, series (≤ 6, 2–3 best) |
| `area` | One series of volume over time | labels, one series |
| `donut` | Parts of a whole, 2–6 slices summing to 100% | labels, one series |
| `stacked` | Parts of a whole across periods/groups | labels, series; totals print on top |
| `waterfall` | Bridge from one total to another | first value = start, later values are signed changes, `"total": "Closing label"`, unit |
| `funnel` | Stage conversion, each step smaller than the previous | labels, one series |
| `scatter` | Two measures per entity | `labels` (same order as points), `series:[{"name":"...","points":[[x,y]]}]`, `xLabel`, `yLabel` |

Options: `"highlight": index` (category), `"highlightSeries": "name" | index`, `"trend": true` or `"cagr"` (growth arrow and rate computed from data — never type a growth percentage in the title yourself), `"target":{"value": 12, "label":"Plan"}`, `"callouts":[{"at":"Q3","text":"..."}]`.

Data rules: one message per chart and the title states it; always give `unit` and period; round values; bars start at zero; do not mix count and percentage on one chart; category/series labels ≤ 22 chars (34 on `hbar`); cite external data in `sources` and mark `[1]`. Never use a chart screenshot or a chart image.

## 6. Diagrams

```json
{"layout":"diagram","title":"One load travels through four levels","diagram":{"kind":"flow","direction":"right","nodes":[{"id":"core","label":"CPU core","body":"Executes the load","icon":"cpu","tag":"1 cycle"},{"id":"l1","label":"L1 cache","body":"32 KB","icon":"layers"},{"id":"l3","label":"L3 cache","body":"Shared","icon":"database"},{"id":"ram","label":"DRAM","body":"Main memory","icon":"server","tag":"~200 cycles"}],"edges":[{"from":"core","to":"l1","label":"address"},{"from":"l1","to":"l3","label":"miss"},{"from":"l3","to":"ram","label":"miss"}],"highlight":"ram"}}
```

| `kind` | Supertype | Limit | Notes |
|---|---|---|---|
| `flow` | Process / pipeline | ≤ 8 nodes | `direction`: `right` (default) or `down`; no edges = simple chain in node order; edge labels name what passes |
| `tree` | Org chart / hierarchy | ≤ 12 nodes | edges from parent to child; requires edges |
| `cycle` | Loop / flywheel | ≤ 7 nodes | nodes in cycle order |
| `hub` | Platform + spokes | ≤ 9 nodes | first node is the centre; 4–6 spokes with a body of ~75 chars, 8 spokes ~60 or labels only |
| `pyramid` | Levels, top = smallest/most important | ≤ 5 | nodes top to bottom |
| `matrix` | 2×2 | exactly 4 nodes | order: top-left, top-right, bottom-left, bottom-right; `"axes":{"x":"Speed","y":"Automation"}` |

Node: `{"id":"a","label":"two or three words","body":"short line","icon":"zap","tag":"optional"}`. `highlight` is a node id. Keep labels short; move detail to body or notes. Node body budgets: hub spoke 75 chars (4–6 spokes) or 60 (8); flow/tree/cycle bodies under ~80 chars read best.

## 7. Icons

Built-in icon names for `features` items and diagram nodes:
zap, shield, shield-check, sparkles, users, rocket, chart-line, chart-bar, chart-pie, trending-up, target, globe, lock, cpu, database, cloud, code, terminal, layers, puzzle, clock, timer, dollar, wallet, credit-card, heart, star, lightbulb, brain, bot, message, mail, phone, search, settings, wrench, gauge, leaf, building, briefcase, graduation, cart, truck, package, smartphone, monitor, workflow, git-branch, megaphone, handshake, award, eye, infinity, check, map, calendar, camera, file, server, network, activity, badge, scale, microscope, stethoscope, plane, car, home, factory, flag, gift, crown, flame, sun, moon, compass, anchor, key, bell.

Anything else: use the icon finder to save an SVG under `public/icons/` and put its path in `icon`. The icon colour is the theme accent.

## 8. Images and Code Cards

- Paths are resolved from the workspace root and must live under `public/`: `public/generated/...`, `public/stock/...`, `public/brand/...`, `public/icons/...`. Files placed in any other folder (including beside the deck JSON) render as missing images.
- Every picture carries `alt` (what is in it) and, when not obvious, `imageWhy`. Card photos take `alt` and `focus` on the item.
- Full-bleed images should be ≥ 1600 px wide. Never reuse one picture on more than two slides. Neighbouring pictures use different crop sides or focus points.
- Generated art: save under `public/generated/`, 16:9 for wide slides, no text in the image, subject on one side with calm space for the title. End every prompt with the deck's one style sentence (the `image_style` string `deck_check` returns). Stock photos should be concrete nouns ("server rack night"), never abstract ideas ("efficiency"), and judged by looking at them.
- **Code cards:** for code, terminal output, hex dumps, and pseudocode, write a small SVG under `public/generated/` with a dark surface, 14–18 lines of monospace (`JetBrains Mono`, fallback `monospace`), syntax colours from the theme (`text`, `muted`, `accent`, `accent2`), and a short filename label. Reference it with `image` on an `image`/`split` slide, or inside `device` as a browser/laptop screenshot. Escape `&`, `<`, and `>` as `&amp;`, `&lt;`, `&gt;`. Keep code correct and runnable or clearly marked as pseudocode. Never use generated-image text for code: it garbles characters.

Minimal SVG code card skeleton:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#0A0D18"/>
  <rect x="48" y="48" width="1184" height="624" rx="16" fill="#121728" stroke="#2A3350"/>
  <circle cx="86" cy="86" r="8" fill="#FF5F56"/><circle cx="112" cy="86" r="8" fill="#FFBD2E"/><circle cx="138" cy="86" r="8" fill="#27C93F"/>
  <text x="170" y="92" fill="#A3A9BD" font-family="JetBrains Mono, monospace" font-size="20">cache_walk.c</text>
  <text x="80" y="170" fill="#F5F1E6" font-family="JetBrains Mono, monospace" font-size="26">for (int i = 0; i &lt; N; i++)</text>
  <text x="80" y="212" fill="#F6C453" font-family="JetBrains Mono, monospace" font-size="26">    sum += matrix[i][j];</text>
</svg>
```

## 9. Capacity Cheat Sheet

| Element | Capacity | Text budget |
|---|---|---|
| `bullets` | 6 max | 160 (≤ 4 bullets), 90 (5–6) |
| `features` | 3, 4, or 6 | body 180 / 105 / 80 |
| `steps` | 3–5 | body 105 (3, 5), 160 (4) |
| `timeline` | 3–6 | body 180 (3), 120 (4–6) |
| `columns` | 3–4 | body 210 (3), 120 (4) |
| `stats` | 3–6 | label 130 (≤ 4), 90 (6) |
| `team` | ≤ 6 | line 130 (≤ 4), 65 (6) |
| `compare` | 2 items | point 45 |
| `bento` | 1 lead + up to 4 tiles | tile body 110, lead `value` 5 chars |
| `table` | 6 cols × 8 rows | cells 2–3 words |
| `chart` | ~12 categories, ≤ 6 series | labels 22 (hbar 34) |
| `diagram` flow / tree / cycle / hub / pyramid / matrix | 8 / 12 / 7 / 9 / 5 / 4 | labels 2–3 words |
| `map` | 8 labelled points | short place names |
| `spotlight-quote` | — | quote 320 |
| `bignumber-story` | — | label and proof 160 each |

## 10. Minimal Valid Deck

```json
{
  "version": 1,
  "title": "Cache Lines in One Minute",
  "theme": {
    "background": "#0A0D18", "surface": "#121728", "text": "#F5F1E6",
    "muted": "#A3A9BD", "accent": "#F6C453", "accent2": "#6CB4EE",
    "font": "Inter", "heading": "Sora", "style": "spotlight", "pack": "keynote",
    "grade": "cinematic",
    "art": {"mood": "luminous, precise, calm", "palette": "navy black, warm gold, cool blue", "subjects": "glowing vectors and abstract data forms", "avoid": "stock people and offices", "grade": "cinematic"}
  },
  "slides": [
    {"layout": "cover", "kicker": "CS in one minute", "title": "Your CPU never reads one byte alone", "subtitle": "Why cache lines decide how fast your code runs"},
    {"layout": "statement", "title": "A cache line is 64 bytes", "highlight": "64 bytes", "body": "Miss once, and the next 63 bytes arrive for free.", "notes": "Start with the counterintuitive fact: the CPU does not fetch the byte you asked for. It fetches a block. That block is called a cache line, and on almost every CPU it is 64 bytes. This one design choice explains why walking an array in order can be ten times faster than walking it by columns. Next we will look at what happens on a miss."},
    {"layout": "steps", "title": "A miss travels down four levels", "items": [{"tag": "1 cycle", "title": "L1", "body": "The core checks its closest cache first."}, {"tag": "12 cycles", "title": "L3", "body": "Misses fall through to shared cache."}, {"tag": "200 cycles", "title": "DRAM", "body": "A whole 64-byte line returns from memory."}], "notes": "Walk through the levels in order. Emphasise the jump between L1 and DRAM: about 200 cycles, enough time for hundreds of instructions. That gap is why locality matters more than instruction count in memory-bound code."},
    {"layout": "closing", "title": "Next: measure your own cache misses", "subtitle": "Run the profiler on one hot loop and post your result."}
  ]
}
```
