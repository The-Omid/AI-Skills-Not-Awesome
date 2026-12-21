---
name: presentation-skill
description: Use when creating or redesigning a presentation, slide deck, tech talk, lecture, paper explainer, video storyboard, or YouTube-style computer-science explainer as a decks/<name>.deck.json for the app's presentation screen. Covers topic structure, channel-inspired visual styles, story spine, slide schema, diagrams, charts, images, speaker notes, and design-critic checks.
license: MIT
metadata:
  author: Tariux
  version: "3.0.0"
  source: https://github.com/Tariux/AI-Skills-Not-Awesome
  category: Content & Presentations
  tags: presentation, slides, deck-json, youtube-style, computer-science, visual-storytelling, design
  output: decks/<name>.deck.json
---

# Presentation Skill — Designed Tech & Computer Science Decks

Turn one idea into a finished deck the presentation screen opens directly: `decks/<name>.deck.json`.
The deck must look like one deliberate visual world, argue its case through its titles alone, and survive the design critic.

## Operating Contract

- **Output:** `decks/<slug>.deck.json` (version 1). Only the `.deck.json` suffix opens as slides. Never build a separate slide web app.
- **One run, one deck.** Be decisive: pick the topic, style, and structure yourself and state assumptions in one line. Ask nothing unless the subject is completely missing or a factual claim needs a source you cannot reach.
- **No fake data.** Never invent statistics, benchmarks, quotes, or sources. Use real, cited numbers, or label illustrative teaching numbers as examples in the notes. Presenter-authored figures take `"ownData": true`.
- **Design before decoration, content before design.** Story spine first; layout second; pictures last.
- **Critic before delivery.** A deck is done only after `scripts/lint_deck.py` passes and the deck critic (`deck_check`) returns `ship` (no errors, score 85 or more) or you have honestly reported what remains.
- **Reply with the result, not the JSON.** Name the file as a link, summarise it in two sentences, state assumptions. Never paste deck contents.

## When to Use

- A talk, lecture, video script, explainer, paper breakdown, architecture review, or release recap that should become slides.
- A request to restyle or redesign an existing `.deck.json`.
- A request for a multi-episode series plan plus the first deck.
- **Not for:** print reports or PDFs (write `reports/<name>.html`), native PowerPoint delivery without the deck format, or marketing one-pagers.

## Workflow

### Phase 0 — Brief in 30 seconds

Write a five-line brief for yourself before any slide. Defaults are already chosen; only change them when the user says otherwise.

| Brief field | Default if unspecified |
|---|---|
| Audience | Curious developers and CS students, comfortable with code, new to the exact topic |
| One thing they must believe | A single sentence with a concrete claim or number |
| Story arc | Mystery → mechanism → visual proof → consequence → recap → next step |
| Mood (three words) | Fits the chosen style world |
| Design style | Pick from the routing table in Phase 2 |
| Length | 12 slides for a video/explainer, 16 for a lecture, 9 for a rapid-fire recap |

If the user gives no subject, choose the highest-leverage unclaimed episode from `references/topic-taxonomy.md` and say which one you chose.

### Phase 1 — Topic and promise

Read `references/topic-taxonomy.md`. Classify the subject by domain and depth (101 foundations, 201 practitioner, 301 deep dive). Then write:

1. **The question** the video answers in one line ("Why does a CPU cache make code 100x faster?").
2. **The promise** the viewer gets ("You will be able to predict which loop is slow by looking at memory layout").
3. **The one big idea** that survives after they forget the details.
4. **The visual proof** — the diagram, chart, number, or demonstration that makes the idea undeniable.

Pick a deck format from `references/outlines.md` (intuition explainer, 100-second burst, lecture, paper breakdown, system teardown, news recap, career roadmap). If the user wants a series, build the series tree first using the taxonomy's series arcs, then make episode 1.

### Phase 2 — Pick one channel-inspired style

Read `references/channel-styles.md` and choose exactly one style world. The channel comparisons are mood shorthand only: never use a channel's logo, presenter likeness, catchphrase, or branding, and never imply endorsement.

| Style | Inspired by the feel of | Use for |
|---|---|---|
| **Intuition** | 3Blue1Brown | Math, algorithms, neural nets, visual proofs |
| **Kinetic** | Fireship | 100-second explainers, tools, releases, hot takes |
| **Chalkboard** | Computerphile | Systems, networking, security, expert explanations |
| **Notebook** | Numberphile, Coding Train | Puzzles, creative coding, history, first principles |
| **Lecture Hall** | CS50, MIT OCW | Courses, exam prep, structured fundamentals |
| **Paper Breakdown** | ML paper channels | Papers, architectures, benchmarks, research |
| **Cinema** | Veritasium, Primer | Science-style narrative hooks, surprising ideas |
| **Flat Vector** | Kurzgesagt | Big-picture systems, friendly overviews |
| **Terminal** | Ben Eater, Low Level Learning | Binary, CPU, memory, assembly, exploits |
| **Editorial** | Quanta, Distill | Computing history, essays, profiles |
| **Stage** | Developer keynotes | Conference talks, launches, demos |

Copy the chosen style's exact `theme` and `art` block from the reference. Never mix two worlds. Set `"grade"` equal to `theme.art.grade`.

### Phase 3 — Story spine (titles only)

Write one line per slide, titles only, before touching layouts. Each content title is a full-sentence takeaway under 9 words where possible: "A cache line is 64 bytes", never "Cache basics". Read the spine top to bottom; it must make the whole argument on its own.

- **Beat sheet:** cover → hook/promise → context → mechanism (2–3 slides) → visual proof (the hero) → twist or trade-off → real-world consequence → recap → closing.
- **Hero moments:** mark one slide in every three or four as the moment a viewer repeats afterwards. Heroes are `statement`, `poster`, `metric`, `bignumber-story`, `spotlight-quote`, `image`, `device`, `map`, `quote`, or a `section` with a background photo.
- **Formats:** video/explainer 10–14 slides; lecture 14–22; rapid-fire 8–12; paper breakdown 10–14. One slide is roughly 30–90 seconds of speech.
- **Titles:** sentence case, concrete nouns and verbs, numbers in the title when they exist. No topic titles ("Overview", "Agenda", "Summary", "Results" alone).
- **Sections:** decks over 14 slides get numbered section dividers with kickers "01", "02" whose titles continue the argument.

### Phase 4 — Slide plan (anchor + layout)

For each spine line choose one visual anchor and one layout from `references/deck-schema.md`:

- A **process or system** → `diagram` (flow, tree, cycle, hub, pyramid, matrix).
- A **number that proves the claim** → `metric` or `bignumber-story`; a comparison of numbers → `chart`.
- A **code snippet or terminal output** → render it as an SVG code card under `public/generated/` and use `image` or `device` (never a blurry text image, never a fake screenshot).
- A **real product or interface** → `device` with a real screenshot.
- A **list of capabilities or pitfalls** → `features`, `columns`, or `compare`.
- A **sequence over time** → `steps` or `timeline`; a **classification** → `table` or `matrix`.
- A **face, place, or object that adds evidence** → `image`, `split`, `mosaic`, or `spotlight-quote`.

Vary layouts: at least six distinct layouts in a 10+ slide deck, never the same layout twice in a row, never three dense slides in a row, never three text-only slides in a row. Flip the tone (`"tone": "dark" | "light" | "accent"`) at least twice per eight slides; use `"accent"` at most once, for the single idea that matters most.

### Phase 5 — Write the deck JSON

Use `references/deck-schema.md` for exact fields, limits, charts, diagrams, and icons.

- Root: `{"version": 1, "title": "...", "theme": {...}, "slides": [...]}`. Put `art` and `grade` inside `theme`.
- Start with `cover`; end with `closing` that carries one next step (subscribe/source/repo/exercise) and a contact or handle line.
- Every content slide gets `notes` (60–120 spoken words: the point, the two or three things to say, a bridge to the next slide). Cover and closing may omit notes.
- External numbers, dates, and claims get `sources` cited as `[1]` in the text. Never fabricate a source.
- Keep every text field inside the budgets in the Hard Limits table; push detail into notes.
- Visuals must be real: charts get units, periods, and a highlight on the point that matters; diagrams get short labels with detail in node bodies or notes.

### Phase 6 — Preflight lint

Run the deterministic checker from the repository root:

```bash
python3 skills/presentation-skill/scripts/lint_deck.py decks/<name>.deck.json
```

It catches broken JSON, colour contrast, missing files or alt text, capacity overflow, layout rhythm, chart and diagram errors, missing notes, and unsourced numbers. Fix every error before rendering.

### Phase 7 — Critic loop

1. Run `deck_check {path: "decks/<name>.deck.json"}`. If slides were written before, use `fix: true` first when the tool offers it (splits, crops, grade).
2. Look at the contact sheet as a designer: one focal point per slide, title read first, images look like one set, no empty thirds, charts readable at a glance.
3. Fix every error, then work down `todo` order. Rework the weakest slides by changing layout or cutting words — do not nudge.
4. Re-run only after changes. Ship when verdict is `ship`: no errors and score 85 or more. Stop after three revise rounds, fix quick errors, deliver the best version, and say what remains.

If `deck_check` is unavailable, say so and rely on the lint script plus a manual checklist from `references/quality-gates.md`; never claim visual verification you did not do.

### Phase 8 — Deliver

Reply with:

- The deck file named as a relative Markdown link once it exists, for example with the label `decks/cpu-cache.deck.json`.
- One or two sentences on what it covers and which style it uses.
- One line that it can be edited inline, presented full screen, and exported to PDF or PowerPoint from the presentation screen.
- One `Assumed: ...` line only when defaults were chosen; open items if a check could not run.

## Design Laws

### Text budgets

| Field | Fits |
|---|---|
| Cover / statement title | 60 characters; poster 1–5 words |
| Content title | Under 9 words; never shrinks below its minimum, keep it under ~70 characters |
| Bullet | 160 chars (up to 4 bullets) or 90 chars (5–6 bullets), max 6 bullets |
| Metric title | 160 chars |
| Features body | 180 (3 cards), 105 (4), 80 (6) |
| Steps body | 105 (3 or 5 steps), 160 (4) |
| Timeline body | 180 (3 entries), 120 (4–6) |
| Columns body | 210 (3 columns), 120 (4) |
| Stats label | 130 (up to 4), 90 (6) |
| Bento small tile | 110; lead `value` 5 chars |
| Compare point | 45 chars |
| Bignumber-story label and proof | 160 each; under 90 reads best |
| Hub spoke body | 75 (4–6), 60 (8) |
| Spotlight quote | 320 chars |
| Chart series or category label | 22 chars (34 on hbar) |

### Colour and contrast

- Body text and muted text ≥ 4.5:1 against the background; large titles ≥ 3:1.
- Accent text is for labels, highlights, and single numbers; never long paragraphs.
- Use `tone` to flip palettes rather than inventing new colours.
- Photos get contrast help from the renderer; keep the subject away from text with `imageFocus`.

### Rhythm and composition

- Every slide has one idea and one visual anchor; use at least two-thirds of the canvas.
- Spread text with whitespace; never fill a slide with cards just because they exist.
- Alternate dense (chart, table, features, bullets) and open (statement, image, metric, quote, section) slides.
- Hero every 3–4 slides; no five slides without one; no three dense or three text-only in a row.
- One picture never appears on more than two slides; neighbouring pictures use different crops or sides.

### Video and lecture pacing

- The first content slide after the cover states the stakes or the puzzle in under 10 spoken seconds.
- Notes are the voiceover script: short sentences, one idea each, numbers spelled for speaking, a bridge at the end.
- Big titles and few words survive phone screens, auto-generated thumbnails, and 1080p video compression.
- End the closing with one concrete next action and where to find the source or code.

## Reference Map

| File | Read when |
|---|---|
| `references/channel-styles.md` | Choosing the look; copy exact theme, art, grade, layouts, voice |
| `references/topic-taxonomy.md` | Choosing, scoping, or sequencing a CS/tech topic or series |
| `references/outlines.md` | Choosing a slide-by-slide format and rhythm template |
| `references/deck-schema.md` | Writing any layout, chart, diagram, table, icon, image, or code card |
| `references/quality-gates.md` | Preflight checklist, thresholds, factuality, accessibility, recovery |
| `scripts/lint_deck.py` | Phase 6 deterministic preflight checker |
| `assets/starter-intuition.deck.json` | Copy-ready Intuition-style deep-CS starter |
| `assets/starter-kinetic.deck.json` | Copy-ready Kinetic-style rapid explainer starter; its SVG code card lives at `public/generated/http3-streams.svg` |

## Fallbacks

- **No image tools or network:** anchor slides with type, diagrams, charts, and metrics; set `theme.artCheck` only as the reference allows; never reference missing files.
- **No `deck_check`:** run the lint script twice, manually verify contrast and limits, and state that slides were not visually rendered.
- **Existing deck to restyle:** keep its content spine and sources, apply one style from `references/channel-styles.md`, then rerun lint and critic.
- **Too long for one deck:** finish episode 1 to `ship`, then list the remaining episode titles from the taxonomy arc; do not cram.
