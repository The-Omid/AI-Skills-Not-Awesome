# Channel-Inspired Style Worlds

Choose **one** style per deck from the table below, copy its exact `theme`, and obey its grammar on every slide.
The channel names describe a visual mood — they are not endorsements and never appear as logos, presenter likenesses, catchphrases, or credits in the deck. Do not mix worlds: a deck looks designed when every slide looks like it came from the same studio.

| Style | Feel | Best for | Pack |
|---|---|---|---|
| Intuition | luminous, precise, calm | math, algorithms, neural nets, visual proofs | keynote |
| Kinetic | electric, sharp, fast | 100-second explainers, tools, releases, hot takes | nightshift |
| Chalkboard | candid, rigorous, unhurried | systems, networking, security, expert concepts | none |
| Notebook | playful, tactile, curious | puzzles, creative coding, history, first principles | none |
| Lecture Hall | clear, academic, grounded | courses, exam prep, structured fundamentals | swiss |
| Paper Breakdown | analytical, crisp, curious | papers, architectures, benchmarks, AI news | boardroom |
| Cinema | dramatic, questioning, cinematic | science-style narrative hooks, surprising ideas | none |
| Flat Vector | friendly, bold, systematic | big-picture systems, friendly overviews | none |
| Terminal | raw, low-level, focused | binary, CPU, memory, assembly, exploits | none |
| Editorial | literary, elegant, reflective | computing history, essays, profiles | none |
| Stage | confident, spacious, polished | conference talks, launches, live demos | keynote |

## Rules That Apply to Every Style

- Copy `theme` exactly, including `art` and `grade`. Set `theme.grade` equal to `theme.art.grade`.
- Flip tone on purpose: use `"tone": "dark"` or `"light"` on 2 slides per 8, and `"tone": "accent"` once for the single most important idea.
- If the deck uses photos on a pack style with 8+ slides: use 3–6 full-bleed photos (spread one per 3 slides), put photos on at least one card grid (`features`/`steps` items with `image`), and keep at most one picture per two slides. A deck whose every slide already has a type, number, chart, or diagram anchor is exempt from the photo quota.
- End every generated-image prompt with one fixed style sentence for the deck; only the subject changes. Save generated assets under `public/generated/`, stock under `public/stock/`, icons under `public/icons/`.
- Never put channel logos, real presenters' faces, or copyrighted characters in images. Use concept art, hardware, diagrams, and original illustration.

---

## 1. Intuition — visual math and deep CS

**Inspired by the feel of:** 3Blue1Brown. **Use for:** linear algebra, calculus, neural networks, algorithms, proofs, graphics, information theory.
**Mood:** luminous, precise, calm.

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
    "subjects": "glowing vectors, geometric constructions, chalk-like curves, layered grids, abstract data forms",
    "avoid": "stock people, offices, clip-art, neon clutter, text baked into images",
    "grade": "cinematic"
  }
}
```

**Visual grammar:** black-stage slides with huge centred type on cover and statement; `diagram` for transformations and pipelines; `chart` and `bignumber-story` for the proof; one glowing SVG or generated illustration per 3–4 slides, subject off-centre with calm dark space for the title. Gold is the insight, blue is the structure.
**Voice:** Ask a deceptively simple question, then answer it in layers of increasing abstraction. Notes say what to look at on screen ("watch the blue vector shrink toward the gold axis").
**Avoid:** bullet lists of definitions, busy slide chrome, more than two accent colours in one diagram.

## 2. Kinetic — rapid-fire developer explainers

**Inspired by the feel of:** Fireship. **Use for:** "X in 100 seconds", framework comparisons, release recaps, dev-tool hot takes.
**Mood:** electric, sharp, fast.

```json
{
  "background": "#08090A",
  "surface": "#111214",
  "text": "#F7F8F8",
  "muted": "#8A8F98",
  "accent": "#22D3EE",
  "accent2": "#A3E635",
  "font": "Inter",
  "heading": "Space Grotesk",
  "style": "grid",
  "pack": "nightshift",
  "grade": "brand",
  "art": {
    "mood": "electric, sharp, fast",
    "palette": "near-black, cyan glow, lime highlight, cold terminal light",
    "subjects": "terminals, code editors, server racks, cables, keyboards, hardware close-ups",
    "avoid": "stock business people, whiteboards with clip-art, cheesy lightbulbs, glossy robots",
    "grade": "brand"
  }
}
```

**Visual grammar:** short punchy titles (4–7 words); `stats`, `compare`, `features`, and `table` carry most slides; code and terminal output as clean SVG code cards or `device` browser frames; one `poster` or `metric` as the hero; cyan for the main subject, lime for the surprise or verdict. Section kickers as two digits ("01", "02").
**Voice:** Open with the verdict, then justify it in three beats. Notes are fast, second-person, concrete: "Here's the part nobody tells you."
**Avoid:** long paragraphs, soft pastel colours, more than five bullets, slow ceremonial section slides.

## 3. Chalkboard — expert systems explanations

**Inspired by the feel of:** Computerphile. **Use for:** operating systems, networking, databases, security concepts, compilers, "how an expert thinks about X".
**Mood:** candid, rigorous, unhurried.

```json
{
  "background": "#14201B",
  "surface": "#1B2B24",
  "text": "#F3EFE2",
  "muted": "#A8B8AE",
  "accent": "#F2C14E",
  "accent2": "#7FB6A4",
  "font": "Source Serif 4",
  "heading": "Archivo",
  "style": "grain",
  "grade": "warm",
  "art": {
    "mood": "candid, rigorous, unhurried",
    "palette": "deep chalkboard green, warm ivory chalk light, muted teal and yellow accents",
    "subjects": "chalk diagrams, old terminals, oscilloscopes, circuit boards, lecture desks, hands drawing",
    "avoid": "glossy 3D renders, corporate stock, neon gradients, cartoon mascots",
    "grade": "warm"
  }
}
```

**Visual grammar:** one hand-drawn-feeling diagram per concept; `split` mixes a short explanation with a photo of real hardware; `quote` or `statement` for the expert's key line; `steps` for packet or syscall journeys; muted teal for context, chalk yellow for the key term.
**Voice:** Explain the way a patient professor does at a whiteboard — define terms in plain words, give one counterexample, connect to a real system. Admit simplifications explicitly in the notes.
**Avoid:** marketing tone, over-polished animations, jargon without a plain-language gloss, long feature grids.

## 4. Notebook — puzzles, history, creative code

**Inspired by the feel of:** Numberphile and The Coding Train. **Use for:** math puzzles, computing history, creative coding, first-principles explanations, "what if we try this?" episodes.
**Mood:** playful, tactile, curious.

```json
{
  "background": "#E9DCC3",
  "surface": "#F6EEDB",
  "text": "#221C14",
  "muted": "#5B4F3D",
  "accent": "#A33308",
  "accent2": "#1C5D99",
  "font": "Manrope",
  "heading": "Fraunces",
  "style": "grain",
  "grade": "warm",
  "art": {
    "mood": "playful, tactile, curious",
    "palette": "warm kraft paper, black marker ink, burnt orange and pen blue accents",
    "subjects": "sketchbook pages, coloured pens, paper cut-outs, vintage computers, puzzle tiles, desk experiments",
    "avoid": "screenshots of slide templates, dark neon, corporate offices, perfect vector icons only",
    "grade": "warm"
  }
}
```

**Visual grammar:** warm paper background with generous margins; `statement` and `diagram` feel like a notebook page; `timeline` for history; `split` with tactile photos; orange for the discovery, blue for the setup. Handwriting-style diagrams work better as clean SVG than generated text images.
**Voice:** Think aloud with the viewer — pose the puzzle, try the obvious answer, show why it fails, then reveal the trick. Notes can include a short tangent and a "try this at home" prompt.
**Avoid:** dark-mode tech aesthetics, dense tables, rushed pacing, unexplained formulas.

## 5. Lecture Hall — courses and exam prep

**Inspired by the feel of:** CS50 and MIT OpenCourseWare. **Use for:** complete lectures, fundamentals series, exam revision, onboarding courses, structured 101–301 teaching.
**Mood:** clear, academic, grounded.

```json
{
  "background": "#F7F5EF",
  "surface": "#FFFFFF",
  "text": "#111827",
  "muted": "#4B5563",
  "accent": "#A51C30",
  "accent2": "#111827",
  "font": "Inter",
  "heading": "Archivo",
  "style": "plain",
  "pack": "swiss",
  "grade": "warm",
  "art": {
    "mood": "clear, academic, grounded",
    "palette": "warm white paper, ink black, deep crimson accent, natural lecture-room light",
    "subjects": "lecture halls, chalkboard derivations, library shelves, vintage computer labs, students debugging",
    "avoid": "startup stock photos, handshakes, glowing AI brains, stock charts",
    "grade": "warm"
  }
}
```

**Visual grammar:** action titles; `agenda` early; `bullets` only for true lists; `diagram`, `steps`, and worked `table` examples carry concepts; a `statement` quick-check question mid-deck with the answer in notes; `closing` gives the problem set or next lecture. Crimson is reserved for the key definition or the current step.
**Voice:** Teach with objectives, worked example, common mistake, and recap. Notes read like a lecturer's script with timing cues ("2 minutes on the example").
**Avoid:** cryptic one-liners, hype, ironic asides, slides that need the speaker to be understood.

## 6. Paper Breakdown — research and benchmarks

**Inspired by the feel of:** ML paper explainer channels. **Use for:** paper readouts, new model architectures, benchmark analysis, AI research news, technical due diligence.
**Mood:** analytical, crisp, curious.

```json
{
  "background": "#FFFFFF",
  "surface": "#F4F4F7",
  "text": "#0F1424",
  "muted": "#4A5268",
  "accent": "#6D28D9",
  "accent2": "#0F1424",
  "font": "Inter",
  "heading": "Inter Tight",
  "style": "plain",
  "pack": "boardroom",
  "grade": "cool",
  "art": {
    "mood": "analytical, crisp, curious",
    "palette": "clean white, ink navy, violet accent, cool lab light, restrained contrast",
    "subjects": "research notebooks, plot close-ups, lab hardware, printed diagrams, chalk equations",
    "avoid": "glowing robot brains, sci-fi androids, generic futuristic cityscapes, stock handshakes",
    "grade": "cool"
  }
}
```

**Visual grammar:** answer first ("The paper cuts attention cost by 4x"); `diagram` for the method; `chart` for results with the baseline highlighted and units; `table` for ablations or comparison; `bignumber-story` for the one headline number; `spotlight-quote` for a sharp claim from the paper; section "Limits and open questions" before the verdict. Every external number gets a source and `[1]`.
**Voice:** Skeptical but fair. Separate what the paper proves, what it shows on its benchmarks, and what the authors speculate. Notes explain terms and call out missing baselines.
**Avoid:** hype adjectives, unlabeled axes, cherry-picked percentages, treating a leaderboard as truth.

## 7. Cinema — narrative science hooks

**Inspired by the feel of:** Veritasium and Primer. **Use for:** counterintuitive CS ideas, "the bug that broke the internet", security stories, physics-of-computing explainers.
**Mood:** dramatic, questioning, cinematic.

```json
{
  "background": "#0C0F14",
  "surface": "#151A22",
  "text": "#F5F7FA",
  "muted": "#9BA8BC",
  "accent": "#FFD60A",
  "accent2": "#FF5C5C",
  "font": "Inter",
  "heading": "Sora",
  "style": "glow",
  "grade": "cinematic",
  "art": {
    "mood": "dramatic, questioning, cinematic",
    "palette": "night black, cold blue haze, one warm yellow beam, deep red for danger",
    "subjects": "data-centre corridors at night, cables, satellite dishes, lone terminals, storm-lit infrastructure",
    "avoid": "cheerful office scenes, cartoon mascots, busy collages, anything with baked-in text",
    "grade": "cinematic"
  }
}
```

**Visual grammar:** story-led spine: question, flawed assumption, evidence, turn, consequence. `cover` and `statement` carry a single image behind big type; `poster` for the one line; `image` or `mosaic` for real places and hardware; `chart` or `metric` for the single damning number; `compare` for myth vs reality.
**Voice:** Build curiosity before the answer. Notes tell a story with tension and payoff; every reveal is earned by evidence on the previous slide.
**Avoid:** clickbait claims the deck does not prove, jump-scare images, and too many facts per slide.

## 8. Flat Vector — big-picture systems, friendly overview

**Inspired by the feel of:** Kurzgesagt. **Use for:** "how the internet works", cloud and compute overviews, climate and energy of computing, beginner-friendly system maps, school talks.
**Mood:** friendly, bold, systematic.

```json
{
  "background": "#0F172A",
  "surface": "#16213A",
  "text": "#F8FAFC",
  "muted": "#A8B7D0",
  "accent": "#FF7A59",
  "accent2": "#2EC4B6",
  "font": "Plus Jakarta Sans",
  "heading": "Sora",
  "style": "mesh",
  "grade": "none",
  "art": {
    "mood": "friendly, bold, systematic",
    "palette": "deep navy, coral orange, teal, soft cream highlights, flat clean shapes",
    "subjects": "abstract system maps, satellites, subsea cables, server islands, city-scale infrastructure",
    "avoid": "photorealistic people, gore, cluttered collages, brand logos",
    "grade": "none"
  }
}
```

**Visual grammar:** cheerful, bold blocks; `diagram` hub and cycle for systems; `features` with simple icons; `stats` with big rounded numbers; `steps` for a packet or request journey; `quote` as a pull-quote. Coral marks the active component, teal marks the surrounding system.
**Voice:** Zoom out to why it matters, then zoom in enough to respect the viewer's intelligence. Notes use analogies, then name where the analogy breaks.
**Avoid:** doom or hype, more than two metaphors in one deck, dark terminal aesthetics.

## 9. Terminal — low-level and security

**Inspired by the feel of:** Ben Eater and Low Level Learning. **Use for:** binary and bits, CPU internals, memory and pointers, assembly, C, OS boot, exploits, CTF write-ups.
**Mood:** raw, low-level, focused.

```json
{
  "background": "#0A0F0A",
  "surface": "#111A12",
  "text": "#E6FFE9",
  "muted": "#8FB596",
  "accent": "#7CFF6B",
  "accent2": "#38BDF8",
  "font": "IBM Plex Sans",
  "heading": "Space Grotesk",
  "style": "grid",
  "grade": "cool",
  "art": {
    "mood": "raw, low-level, focused",
    "palette": "phosphor green on near-black, cool blue traces, hardware-lit desk, high contrast",
    "subjects": "breadboards, chips, logic analysers, oscilloscopes, serial terminals, wiring, hex dumps",
    "avoid": "matrix-style green rain clichés, hooded hackers, glossy futuristic interfaces, stock offices",
    "grade": "cool"
  }
}
```

**Visual grammar:** `diagram` for bit layouts, buses, and memory maps; `table` for opcode or memory dumps; `steps` for instruction cycles; SVG code cards with monospace and real register names; `bignumber-story` for a cycle count or memory address; `split` with hardware photos. Green means "signal", blue means "clock/control".
**Voice:** Show, don't hand-wave: concrete values, exact addresses, real compiler or terminal output. Notes walk through one instruction or byte at a time.
**Avoid:** invented hex dumps, incorrect assembly, unexplained jargon, decorative glitch effects over text.

## 10. Editorial — computing history and essays

**Inspired by the feel of:** Quanta Magazine and Distill. **Use for:** history of computing, profiles of inventors, technology and society essays, longform video essays, design analysis.
**Mood:** literary, elegant, reflective.

```json
{
  "background": "#F4EFE6",
  "surface": "#FFFAF2",
  "text": "#1D1A16",
  "muted": "#6B6157",
  "accent": "#A64A22",
  "accent2": "#2F6F5E",
  "font": "Source Serif 4",
  "heading": "Fraunces",
  "style": "grain",
  "grade": "warm",
  "art": {
    "mood": "literary, elegant, reflective",
    "palette": "warm cream paper, ink black, terracotta and deep teal, soft archival light",
    "subjects": "archival computers, portrait-free hands at work, old books and notebooks, early machines, newspaper textures",
    "avoid": "modern tech stock, neon, meme imagery, busy collages, text-heavy images",
    "grade": "warm"
  }
}
```

**Visual grammar:** essay rhythm; `statement` and `poster` for thesis lines; `timeline` for eras; `spotlight-quote` for real documented quotes with source; `split` with archival photos; `chart` only when data is sourced and necessary. Terracotta marks the turning point, teal marks context.
**Voice:** Narrative and precise; attribute every quote and historical claim; let the notes carry the story while slides hold the image and the line.
**Avoid:** presentism, invented quotes, portrait celebrity framing without verified likeness, decorative serif text that shrinks too small.

## 11. Stage — conference talks and launches

**Inspired by the feel of:** developer keynotes. **Use for:** conference talks, product or API launches, live demos, all-hands technical presentations, "what's new" sessions.
**Mood:** confident, spacious, polished.

```json
{
  "background": "#000000",
  "surface": "#141416",
  "text": "#F5F5F7",
  "muted": "#86868B",
  "accent": "#2997FF",
  "accent2": "#BF5AF2",
  "font": "Inter",
  "heading": "Inter Tight",
  "style": "spotlight",
  "pack": "keynote",
  "grade": "none",
  "art": {
    "mood": "confident, spacious, polished",
    "palette": "pure black stage, soft studio rim light, cool blue accent, glass-like highlights",
    "subjects": "product close-ups, hardware detail, clean device photography on dark seamless surfaces",
    "avoid": "busy backgrounds, stock people, clip-art, screenshots with unreadable tiny text",
    "grade": "none"
  }
}
```

**Visual grammar:** one idea per slide with a lot of air; `cover` huge and centred; `statement` and `poster` for the reveal; `device` with real screenshots; `features` or `bento` for capabilities; `steps` for the demo path; `closing` with the link or QR-handle. Flip to `"tone": "light"` for one dense benchmark or developer slide to let the room breathe.
**Voice:** Calm and declarative; the title is the claim, the notes are the proof. Demo steps name exactly what to click and what the viewer should notice.
**Avoid:** clutter, apologising, more than one accent use of purple, slides that repeat what the speaker will say word for word.
