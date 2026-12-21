# Deck Formats and Slide Outlines

Pick one format for the deck. Each row is a validated rhythm: no layout repeats twice in a row, no three dense slides in a row, a hero moment every 3–4 slides, at least six distinct layouts, cover first, closing last. Hero slides are marked `*`.

Dense slides: `bullets`, `chart`, `table`, `features`, `steps`, `timeline`, `compare`, `columns`, `agenda`, `stats`. Open slides: `cover`, `statement`, `poster`, `section`, `image`, `device`, `mosaic`, `map`, `quote`, `spotlight-quote`, `metric`, `bignumber-story`, `split`, `gallery`, `closing`.

**Visual anchor rule (learned from the critic):** on a pack-style deck (keynote, nightshift, swiss, boardroom) without photographs, every slide must carry an anchor of its own — big type, a number, a chart, a diagram, or an icon grid. A bare `compare` or `bullets` slide counts as "no visual anchor" and turns the photo rule into an error. Either add a full-bleed photo (`background` / `image`), or use a `diagram` (matrix or flow) or `bignumber-story` instead. When every slide has an anchor, a photo-free pack deck ships with the photo rule as advice only.

## Story Spine Before Layouts

Write the titles first as one line each. Use this arc as a default:

1. **Hook** — a surprising fact, cost, or question the viewer cannot ignore.
2. **Promise** — what they will be able to explain or predict by the end.
3. **Context** — the system or history they need (one slide, not five).
4. **Mechanism** — two or three slides that build the idea in order.
5. **Visual proof** — the hero slide: diagram, number, chart, or demo that settles it.
6. **Twist or trade-off** — what breaks, what it costs, when the simple story lies.
7. **Consequence** — where this shows up in real systems or their own code.
8. **Recap** — the poster line; one thing to remember.
9. **Closing** — next action, next episode, source or exercise.

## Format 1 — Intuition Explainer

**Style:** Intuition (or Notebook for light mode). **Length:** 12 slides · 8–12 min video.
**Best for:** algorithms, math, neural nets, "why does X behave like that".

| # | Layout | Role | Title formula |
|---|---|---|---|
| 1 | `cover` | Topic and promise | "Why a cache line makes code 100x faster" |
| 2 | `statement`* | The puzzle or paradox | "Your CPU never reads one byte alone" |
| 3 | `diagram` | The system, in one picture | "A load travels through four levels" |
| 4 | `stats` | Scale of the gap | "One miss costs 200 cycles" |
| 5 | `statement`* | The trick | "Memory moves in 64-byte blocks" |
| 6 | `split` | Picture the mechanism | "A line is a row, not a cell" |
| 7 | `diagram` | Step-by-step mechanism | "The line fills left to right" |
| 8 | `bignumber-story`* | The proof number | "A sequential walk is 8x faster" |
| 9 | `chart` | Compare the naive method | "Row-major beats column-major on large grids" |
| 10 | `diagram` | Contrast the two walks | "Row-major uses each line; column-major wastes it" |
| 11 | `poster`* | One line to remember | "Speed is proximity" |
| 12 | `closing` | Next step | "Try the 64-byte experiment" |

Notes: 60–120 words each; tell the viewer what to look at on the diagram; keep one metaphor for the whole deck.

## Format 2 — 100-Second Burst

**Style:** Kinetic. **Length:** 9 slides · 60–150 s short.
**Best for:** tools, syntax, comparisons, release reactions, quick facts.

| # | Layout | Role | Title formula |
|---|---|---|---|
| 1 | `cover` | Name the subject fast | "HTTP/3 in 100 seconds" |
| 2 | `statement`* | Verdict up front | "HTTP/3 fixes one specific bottleneck" |
| 3 | `stats` | Three hard numbers | "1 RTT, no head-of-line blocking" |
| 4 | `diagram` | How the pieces fit | "QUIC carries streams over UDP" |
| 5 | `device`* | Code or terminal card | "The handshake is one round trip" |
| 6 | `bignumber-story` | Before vs after as one number | "QUIC saves one round trip before data flows" |
| 7 | `table` | Decision matrix | "When to switch and when not to" |
| 8 | `poster`* | Final verdict line | "Streams without the queue" |
| 9 | `closing` | Link or try-it step | "Enable it at the edge and measure" |

Notes: 35–70 words, second person, short sentences. No section slides. Every title under 8 words.

## Format 3 — Expert Systems Explainer

**Style:** Chalkboard (or Terminal for low-level). **Length:** 14 slides · 12–18 min.
**Best for:** OS, networking, databases, security, compilers — "how an expert thinks about X".

| # | Layout | Role | Title formula |
|---|---|---|---|
| 1 | `cover` | System and why it matters | "What actually happens at a syscall" |
| 2 | `statement`* | The real question | "Your program cannot talk to the kernel directly" |
| 3 | `diagram` | Map of the system | "User space, kernel, hardware" |
| 4 | `steps` | The journey | "Five steps from printf to write()" |
| 5 | `bullets` | Three terms to know | "Mode, trap, return value" |
| 6 | `image` | Real hardware or place | "The CPU has a privilege level bit" |
| 7 | `diagram` | The mechanism in detail | "The trap flips the mode and jumps to the handler" |
| 8 | `table` | Common syscalls compared | "What each syscall covers" |
| 9 | `statement`* | The subtlety | "A syscall is a function call with a border crossing" |
| 10 | `split` | Cost or real trace | "A syscall costs hundreds of nanoseconds" |
| 11 | `metric`* | Quantify the cost | "A loop of syscalls can be 100x slower than one buffered call" |
| 12 | `compare` | Right way vs wrong way | "Buffered writes vs one write per byte" |
| 13 | `quote` | Field quote or rule of thumb | "The kernel is the only code that runs in both worlds" |
| 14 | `closing` | Practical next step | "Run strace on your next program" |

Notes: define every term plainly, give one counterexample, admit every simplification.

## Format 4 — Lecture

**Style:** Lecture Hall (or Notebook for a short workshop). **Length:** 18–20 slides · 30–50 min.
**Best for:** full lessons, course modules, exam revision, onboarding.

| # | Layout | Role | Title formula |
|---|---|---|---|
| 1 | `cover` | Course and audience | "Operating Systems 04: Virtual Memory" |
| 2 | `agenda` | Roadmap | "Today: address spaces, page tables, and faults" |
| 3 | `features` | Learning objectives | "You will be able to translate an address by hand" |
| 4 | `statement`* | Why it matters | "Every process lives in an illusion of its own memory" |
| 5 | `section` | Chapter 1 | "01 — The address space" |
| 6 | `diagram` | Concept picture | "Virtual addresses to physical frames" |
| 7 | `steps` | Worked example | "Walk one 32-bit address through a two-level table" |
| 8 | `split` | Real-world hook | "Why your program crashes at 0x0" |
| 9 | `table` | Values or comparison | "Page size, offset bits, and index bits" |
| 10 | `statement`* | Quick check | "If the TLB misses, who walks the page table?" |
| 11 | `section` | Chapter 2 | "02 — Faults and the TLB" |
| 12 | `diagram` | Mechanism | "A page fault pauses the load and enters the kernel" |
| 13 | `chart` | Evidence | "TLB coverage falls as working sets grow" |
| 14 | `image`* | Real system | "An address space is backed by physical RAM and disk" |
| 15 | `diagram` | Common mistake | "Minor faults are cheap; major faults hit disk" |
| 16 | `bignumber-story`* | Headline result | "One context switch flushes the TLB unless tagged" |
| 17 | `features` | Cheat sheet | "Five rules for reasoning about pages" |
| 18 | `statement`* | Recap | "An address is a question the hardware answers" |
| 19 | `closing` | Problem set and next lecture | "Exercise: translate these four addresses" |

Keep the quick-check answer in the notes. Notes read like a lecturer's script with timing cues.

## Format 5 — Paper Breakdown

**Style:** Paper Breakdown. **Length:** 13 slides · 10–15 min.
**Best for:** papers, new architectures, benchmark analyses, technical due diligence.

| # | Layout | Role | Title formula |
|---|---|---|---|
| 1 | `cover` | Paper and venue | "FlashAttention in 12 minutes" |
| 2 | `statement`* | The claim in one line | "Attention is fast, but moving data is not" |
| 3 | `features` | Contributions | "Three ideas: tiling, recomputation, online softmax" |
| 4 | `diagram` | Method overview | "Keep tiles in fast SRAM, never materialise the matrix" |
| 5 | `statement`* | Key trick | "Softmax normalises one row at a time" |
| 6 | `steps` | Algorithm | "Four steps per tile" |
| 7 | `chart` | Headline result | "Runtime drops 3x while attention is still exact" |
| 8 | `spotlight-quote`* | Authors' scope or quote | "Exact attention, not an approximation" |
| 9 | `table` | Ablations and baselines | "Where the speedup comes from" |
| 10 | `chart` | Scaling behaviour | "The gap grows with sequence length" |
| 11 | `poster`* | What it does not prove | "Faster kernels do not fix long-context reasoning" |
| 12 | `features` | Limitations | "Three caveats before you deploy it" |
| 13 | `closing` | What to read next | "Read the paper's online-softmax appendix next" |

Every chart gets the paper or benchmark as source; never generalise beyond the tested setup. Notes separate "proven", "measured", and "speculated".

## Format 6 — System Teardown ("How X Works")

**Style:** Flat Vector for beginner-friendly, Cinema for narrative, Terminal for low-level. **Length:** 12 slides · 10–15 min.
**Best for:** URL-to-page, Git internals, Docker, YouTube video delivery, a CPU executing code.

| # | Layout | Role | Title formula |
|---|---|---|---|
| 1 | `cover` | The everyday action | "What happens when you press Enter on a URL" |
| 2 | `statement`* | The hidden journey | "One address bar press crosses five systems" |
| 3 | `diagram` | The full path map | "DNS, TCP, TLS, HTTP, render" |
| 4 | `steps` | Stage 1 | "Your browser asks the resolver for an IP" |
| 5 | `split`* | Zoom into the resolver | "The answer is cached at four levels" |
| 6 | `diagram` | Stage 2 mechanics | "TCP opens one byte-direction at a time" |
| 7 | `table` | State at this stage | "What each side remembers after the handshake" |
| 8 | `bignumber-story`* | Cost of this stage | "The handshake costs one round trip" |
| 9 | `steps` | Stage 3 | "HTTP asks for one file, the server answers in bytes" |
| 10 | `compare` | Myth vs reality | "The page is not loaded when the HTML arrives" |
| 11 | `poster`* | One-line takeaway | "The internet is layers all the way down" |
| 12 | `closing` | Inspect it yourself | "Open DevTools and watch the waterfall" |

## Format 7 — News or Release Recap

**Style:** Kinetic or Stage. **Length:** 9 slides · 4–8 min.
**Best for:** new framework versions, model releases, outages, security advisories, industry moves.

| # | Layout | Role | Title formula |
|---|---|---|---|
| 1 | `cover` | Event and date | "Inside the 2026 HTTP/3 update" |
| 2 | `statement`* | What changed in one line | "Servers can now migrate connections mid-transfer" |
| 3 | `stats` | Three concrete numbers | "Zero dropped streams, one round trip" |
| 4 | `compare` | Before vs after | "Old behaviour vs new behaviour" |
| 5 | `device`* | Screenshot or code card | "Here is the new header in action" |
| 6 | `chart` | Measured impact | "Latency falls most on mobile networks" |
| 7 | `features` | Who should care | "Three teams that should test this week" |
| 8 | `poster`* | Verdict | "Worth adopting where connections are flaky" |
| 9 | `closing` | How to try it | "Test it behind one feature flag first" |

Never state a benchmark number without the test setup and source. Distinguish vendor claims from independent measurements.

## Format 8 — History or Video Essay

**Style:** Editorial (or Notebook). **Length:** 11 slides · 10–15 min.
**Best for:** computing history, profiles, technology and society, "how we got here".

| # | Layout | Role | Title formula |
|---|---|---|---|
| 1 | `cover` | Person, idea, or era | "The algorithm written before the machine" |
| 2 | `statement`* | Thesis | "Ada Lovelace saw computation before hardware existed" |
| 3 | `image`* | Archival context | "The Analytical Engine was never completed" |
| 4 | `timeline` | Eras and turning points | "From notes to engines to software" |
| 5 | `split` | Key person or idea | "Note G described a method, not just a calculation" |
| 6 | `spotlight-quote`* | Verified quote | "The Analytical Engine weaves algebraical patterns" |
| 7 | `diagram` | How the idea worked | "A loop over Bernoulli numbers in her own notation" |
| 8 | `chart` | Evidence of impact | "The lineage from punched cards to stored programs" |
| 9 | `statement`* | What changed | "Software became thinkable before it became buildable" |
| 10 | `poster`* | The line to remember | "Ideas outrun their machines" |
| 11 | `closing` | Further reading | "Read the 1843 translation and its notes" |

Every quote is exact and attributed with a source; every historical claim is checkable.

## Format 9 — Roadmap or Career Deck

**Style:** Lecture Hall or Kinetic. **Length:** 10 slides · 8–12 min.
**Best for:** learning paths, interview prep, team onboarding, tool adoption.

| # | Layout | Role | Title formula |
|---|---|---|---|
| 1 | `cover` | Skill and outcome | "From zero to systems engineer in 90 days" |
| 2 | `statement`* | Myth to kill | "You do not need to learn 12 languages" |
| 3 | `diagram` | Skills map | "Four layers: machine, OS, network, code" |
| 4 | `steps` | 90-day plan | "Three phases, one project each" |
| 5 | `table` | Checklist and resources | "What to read, build, and measure" |
| 6 | `metric`* | Realistic outcome | "One working HTTP server beats ten course certificates" |
| 7 | `diagram` | Habits before and after | "Tutorial loops vs build–break–explain" |
| 8 | `features` | Pitfalls | "Four ways learners stall" |
| 9 | `poster`* | Rule | "Ship small, explain it, repeat" |
| 10 | `closing` | First task today | "Start with the 64-byte cache experiment" |

## Title Formulas That Pass the Critic

- Claim with number: "A cache miss costs 200 cycles", "TLS 1.3 cuts the handshake to one round trip".
- Myth correction: "Containers are not tiny virtual machines", "Big-O is not a speed measurement".
- Mechanism: "The trap flips the mode and jumps to the handler".
- Consequence: "Row-major walks are 8x faster on large grids".
- Question title only when the answer is the payoff and the next slide answers it.

Avoid: "Introduction", "Overview", "Agenda" alone, "Part 1", "What is X?", "Let's talk about X", "Everything you need to know about X". Keep titles parallel inside a section, use sentence case, and put the keyword first or second.

## Video Packaging Notes (optional)

- **First 10 seconds:** cover followed immediately by the hero statement or puzzle; the notes for slide 2 are your hook.
- **Thumbnail text:** 2–4 words taken from the `poster` or the highlighted phrase in the `statement`, never a second title.
- **Chapters:** section slides, or hero slides when the deck has no sections.
- **Description:** list the sources from the slide `sources` arrays, and link the next episode in the series arc.
- **Pacing:** 30–90 seconds per slide for video; a lecture deck runs 1.5–3 minutes per concept slide.
- **Sound-off viewing:** every slide must communicate from its title, anchor, and one visual without the speaker.
