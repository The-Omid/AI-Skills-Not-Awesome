# Quality Gates, Factuality, and Recovery

A deck ships when it passes the deterministic preflight, the design critic, and the factual checklist below. The numeric gates are not suggestions.

## Hard Thresholds

| Gate | Threshold |
|---|---|
| Deck critic verdict | `ship` — zero errors and score ≥ 85 / 100 (story, rhythm, imagery, craft, data) |
| Text contrast | Body and muted text ≥ 4.5:1 on the slide background; large display text ≥ 3:1 |
| Accent contrast | ≥ 4.5:1 preferred; never below 3:1, and never used for paragraphs |
| Distinct layouts | ≥ 6 in any deck of 10+ slides |
| Consecutive layouts | Never the same layout twice in a row |
| Dense run | Never 3 dense slides (`bullets`, `chart`, `table`, `features`, `steps`, `timeline`, `compare`, `columns`, `agenda`, `stats`) in a row |
| Text-only run | Never 3 text-only slides in a row |
| Hero cadence | At least one hero slide every 3–4 slides; never 5 slides without one |
| Tone | At least 2 slides on the opposite tone per 8 slides; `accent` tone at most once per deck |
| Structure | First slide `cover`; last slide `closing` with one clear next step |
| Notes | 60–120 spoken words on every content slide (cover and closing optional) |
| Sources | Every external number, date, benchmark, or claim has a source cited `[n]`, or the slide has `"ownData": true` |
| Title length | Under 9 words where possible; cover/statement ≤ 60 chars; never rely on shrink-to-fit |
| Field budgets | See the Capacity Cheat Sheet in `references/deck-schema.md` |
| Images | Every image has `alt`; full-bleed images ≥ 1600 px wide; none reused on more than 2 slides |
| Charts | Unit and period present, highlight on the point that matters, labels ≤ 22 chars (34 on hbar), donut 2–6 slices summing to 100% |
| Diagrams | Within node limits, edges reference real node ids, labels 2–4 words |
| Revision rounds | Maximum 3 critic rounds; then deliver the best version and state what remains |

## Visual Anchor Rule on Pack Decks

Deck check treats a slide with no visual anchor (a bare `compare` or `bullets` layout on a pack deck) as the trigger for `art-no-photos`. On a pack deck of 8+ slides without photographs:

- Replace a bare `compare` with a `diagram` (a 2×2 `matrix` or a two-branch `flow`) or a `bignumber-story` with a sourced number.
- Replace a bare `bullets` slide with `features` (icon grid), `diagram`, or `table` with a highlighted column.
- When every slide has an anchor, the photo quota becomes advice and the deck can ship photo-free. Do not silence the advice with `artCheck: "off"` unless the user explicitly asked for no photos.

## Preflight — Before Rendering

Run from the repository root:

```bash
python3 skills/presentation-skill/scripts/lint_deck.py decks/<name>.deck.json
```

Fix every reported error. Warnings are advisory and should be reduced to zero where practical. The script checks JSON validity, root contract, theme contrast, art block consistency, layout sequence, text budgets and capacities, image paths and alt text, chart and diagram integrity, sources/ownData, and speaker notes — everything that does not require a browser render.

Manual preflight while drafting:

- [ ] Read the spine titles alone. Do they tell the whole argument as a paragraph?
- [ ] Does every slide have one idea and one visual anchor, with at least two-thirds of the canvas used?
- [ ] Would a viewer on a phone at 1080p read the title in two seconds?
- [ ] Does the closing give one concrete next action (not just "Thank you")?
- [ ] Is every number real, sourced, or clearly labelled as an illustrative example?
- [ ] Does any code sample compile or run as shown? If not, it is labelled pseudocode.

## Critic Loop — Issue Codes and Fixes

Run `deck_check {path: "decks/<name>.deck.json"}`. Use `fix: true` for automatic splits, crops, and grade propagation, then rework by hand. Look at the contact sheet before reading the issue list.

### Craft

- `text-shrunk`, `text-cut`, `text-tight`, `long-field` — a text exceeds its place. Shorten that field, move detail to notes, or split the slide. The message names the field and character count.
- `over-capacity` — too many bullets, cards, steps, stats, or table rows. Split the slide or switch layout.
- `overflow`, `overlap`, `clip` — shorten text or reduce the visual size; never accept clipped content.
- `tiny-text` — text renders below 11 px. Cut words; do not shrink the slide.
- `low-contrast`, `contrast-text`, `contrast-muted`, `contrast-accent`, `contrast-surface` — adjust the theme colour or set `imageTreatment: "darken"` / move `imageFocus`.
- `broken-image`, `missing-image` — fix the path or create the asset.

### Rhythm

- `empty-area` — the slide uses too little canvas. Add a visual anchor, switch to a denser layout, or merge with a neighbour.
- `photo-strip` — a photo card is too wide and short; use fewer cards or give the photo a proper layout.
- `repeat-layout` — change the second slide's layout (bullets → diagram, chart → metric).
- `no-breather`, `text-run`, `no-hero` — insert a hero slide (statement, poster, metric, bignumber-story, quote, image) or flip a dense slide into a diagram/chart.
- `art-flat-tone` — flip a section, the big number, and the closing with `"tone": "light"` or `"dark"`.
- `no-cover`, `no-closing`, `monotone` — restore cover/closing and reach six distinct layouts.

### Story

- `topic-title` — rewrite the title as a claim or takeaway.
- `story-spine` — too many titles are labels. Rewrite the spine first, then the slides.
- `duplicate-title`, `wordy-title`, `long-title`, `long-bullet`, `long-body` — cut and sharpen.
- `weak-cover` — no picture and weak type. Use a short bold title or a full-bleed background.
- `closing-no-ask` — add one next step and where to find more.
- `no-notes` — write the voiceover script for that slide.

### Pictures

- `no-art-direction`, `art-incomplete`, `grade-unset`, `grade-mismatch`, `grade-unknown` — complete the `theme.art` block and make `theme.grade` equal `art.grade`.
- `image-no-alt`, `image-vague-alt` — describe what is actually in the image.
- `image-off-brief` — the picture shows something the art direction avoids; replace it.
- `image-reused`, `image-small`, `same-crop`, `mixed-grades` — vary pictures, use ≥ 1600 px for full-bleed, set `focus`/`imageFocus`, and apply one grade.
- `art-no-photos`, `art-few-photos`, `art-text-cards` — when the deck uses photos, spread 3–6 full-bleed photos across 8+ slides and put photos on one card grid. Advice disappears when every slide already has a type, number, chart, or diagram anchor.

### Data and diagrams

- `chart-empty`, `chart-mismatch`, `chart-highlight`, `chart-dense`, `donut-slices`, `funnel-order`, `long-chart-label` — fix values, labels, highlight index, or chart type.
- `no-diagram`, `diagram-small`, `diagram-edges`, `diagram-crowded`, `diagram-label`, `diagram-highlight` — repair node ids, edges, labels, node count, or highlight.
- `no-sources`, `bad-source`, `unsourced-number` — add real sources with `[n]` citations, or set `"ownData": true` for your own figures.
- `map` — reduce labelled points or use values only for clustered places.

## Factuality and Technical Accuracy

- **No invented facts.** Statistics, dates, benchmark numbers, quotes, and sources must be real and verifiable. If you cannot verify a number, omit it or mark the slide's data as an illustrative example in the title or notes — never attach a fake citation.
- **Benchmarks need setup.** State hardware, model, dataset, and what was measured. Distinguish vendor claims from independent measurement. Do not generalise beyond the test.
- **Code must be right.** Code cards show real, correct syntax. If an example is simplified, label it "simplified" in the code card header or notes. Never let a generated image contain code or terminal text.
- **Quotes need attribution.** Exact words, speaker, work, and date where known. Paraphrase without quotation marks if unsure.
- **History needs care.** Use primary or reputable secondary sources. Do not repeat myths (for example, that Ada Lovelace's program was ever executed — it was not; that ENIAC's programmers were "hidden" — credit them accurately).
- **Security content stays defensive.** Explain vulnerabilities and mitigations; no operational attack instructions against live systems.
- **Numbers in titles must match the chart.** If the chart values are illustrative, say so.
- **Re-read every slide title against its anchor.** A title that claims more than the chart or diagram shows is a defect even if the critic cannot detect it.

## Accessibility and Readability

- Contrast passes the gates above; never encode meaning by colour alone (add a label, icon, or shape).
- Alt text describes the content and function, not "image of".
- Titles carry the point so a viewer who cannot see the picture still gets the argument.
- Font sizes stay readable: no content scaled below 75%; if text shrinks, cut words instead.
- Speaker notes are plain spoken language, expanded acronyms on first use in the slide or notes.
- Avoid flashing or strobing effects; respect `prefers-reduced-motion` in any HTML companion (decks themselves animate gently in present mode).

## Video and Lecture Checks

- Hook within the first two slides: the second slide's title or notes states the stake, cost, or puzzle.
- One slide carries one idea; a slide with two titles is two slides.
- Notes are speakable: read them aloud; if a sentence needs a breath in the middle, split it.
- Series continuity: the closing names the next episode from the series arc.
- Every title reads well as a chapter marker and as a thumbnail line.
- The deck works muted: a viewer skipping with sound off can follow the titles alone.

## Recovery When Tools Are Missing

| Missing capability | Do this | Say this |
|---|---|---|
| `deck_check` / browser render | Run lint twice; manually verify contrast, limits, and rhythm; inspect JSON. | "Slides were not visually rendered; lint passed." |
| Image search / generation | Use type, diagram, chart, metric, and SVG code-card anchors; omit `image` fields. | "No photographs were added." |
| Network access for sources | Use only facts already verified in the provided material; drop unverifiable claims. | "Claims need a source before publication." |
| Icon lookup | Use only the built-in icon names listed in the schema. | Nothing unless an icon was dropped. |
| Starter decks or PPT import | Build the deck directly from the schema and starter JSON. | Nothing. |

Never claim a check passed unless it actually ran. Never deliver a deck with known errors without naming them.

## Delivery Response

Keep the final reply short and useful on a phone:

1. Link to the file: `[decks/name.deck.json](decks/name.deck.json)`.
2. One or two sentences: topic, format, style, slide count, and the one idea.
3. Note that it can be edited inline, presented full screen, and exported to PDF or PowerPoint from the presentation screen.
4. `Assumed: ...` only if you chose defaults (style, length, audience).
5. What remains open only if a required check could not run.
