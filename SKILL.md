---
name: print-study-pdf
description: >-
  Generate polished, publication-grade, English-only A4 digital PDFs modeled on
  Anthropic Engineering's monograph style using LaTeX (KOMA-Script +
  Tectonic/XeLaTeX) and warm-stone editorial vector SVG diagrams & charts
  (composable with `diagram`). Strictly English-only structure—zero
  Chinese translations, bilingual companion blocks, or Chinese captions inside
  generated PDFs (even when source notes or conversation prompts are in Chinese,
  translate and synthesize into plain, direct, easy-to-read English using exact
  technical terms and simple everyday wording—never over-complicated or ornate).
  Built purely for high-DPI screen reading and effortless reader annotation
  (Zotero/PDF highlights & drawn boxes): pure gallery-white canvas, zero noisy
  callout boxes or dark banners, crisp serif/sans typography, and warm-stone
  storytelling diagrams. Follows a rigorous 6-stage engineering-narrative arc—
  mental model hook, causal problem escalation, mechanism decomposition,
  unifying model, honest metrics/regressions, and distilled principles—strictly
  banning vague platitudes and hollow filler.
---

# English Editorial Research & Engineering PDF (`print-study-pdf`)

Create **clean, calm, visually captivating, strictly English-only A4 digital PDFs** modeled on **Anthropic Engineering's long-form monograph aesthetic**, built with **KOMA-Script (`scrartcl`) + Tectonic / XeLaTeX** and **warm-stone storytelling vector SVG graphics**, designed exclusively for high-resolution screen reading and effortless personal annotation (Zotero Reader, tablets, desktop PDF viewers).

## Signature Aesthetic & Format

1. **Strictly English-Only, Plain & Precise by Default (Zero Chinese, Zero Over-Complication)**
   - Every generated PDF uses a **pure English structure** from top to bottom: English eyebrow category, English title & optional subtitle, English metadata, English headings, English prose, English bullet lists, English tables, English code comments, English SVG labels, and English figure captions.
   - **No Chinese companion paragraphs, no bilingual subtitle lines, and no Chinese translations** inside the PDF. When the user's prompt, conversation history, or source notes are in Chinese, translate and synthesize every fact, number, mechanism, and example into **plain, clear, direct English**.
   - **Precise words, simple phrasing (never show off vocabulary)**:
     - Keep **domain and technical terms exact** (`ReadView`, `WAL`, `Next-Key Lock`, `backpressure`, `idempotent`, `P99`), while keeping all surrounding prose in **simple, everyday English**—just like Anthropic Engineering's own essays (*"About a quarter of inputs matched at first"*, *"Two falls from changes on the Rust side"*).
     - Prefer **common, exact words over fancy or GRE-style synonyms**: write `use` (not `utilize`), `fix` (not `remediate`), `cause` (not `precipitate`), `split` (not `bifurcate`), `drop` (not `attenuate`), `grow` (not `proliferate`), `check` (not `ascertain`), `show` (not `elucidate`), `start` (not `commence`).
     - Prefer **short, clean, active sentences** (~12–22 words, one main idea per sentence) over long, multi-clause academic sentences so readers—including non-native English engineers—can read fast, grasp the mechanism on the first pass, and annotate effortlessly.

2. **Pure Gallery-White Canvas — Built for Zotero Highlighting & Box-Drawing**
   - **Zero noisy callout boxes, zero heavy dark banners, zero drop shadows on prose, and zero rainbow card clutter.**
   - Over 95% of every page stays pure white with crisp deep-charcoal Charter serif prose (`#14171F`) and clean sans headings so the reader's own yellow/green/pink highlights, underlines, and hand-drawn annotation boxes stand out with 100% clarity.
   - Visual rhythm comes from **clean editorial typography** (crisp masthead, left-ruled opening `leadbox`, numbered sections with two-tone hairlines, bold run-in thesis paragraphs, clean square-bullet lists, subtle zebra tables) paired tightly with **high-craft warm-stone storytelling diagrams & charts**.

3. **Warm-Stone Editorial Storytelling Diagrams & Charts (Unified with `diagram`)**
   - Every figure sits inside a signature **Warm Stone gallery mat (`#E8E5DC`)** framing a **spacious Cream-White rounded stage (`#FAF9F5`, `rx="14"`)**, using warm oatmeal sub-panels (`#EAE7DF`), muted putty dot-grid backdrops (`#D6D2C7`), and calm organic accents: **Forest Emerald (`#1B7F5C`)**, **Terracotta Crimson (`#B83B35` / `#C85A3E`)**, **Soft Sky Blue (`#3B76B8`)**, and **Editorial Lavender (`#6D4DC7`)**.
   - Figures use **concise, conversational plain English labels** with concrete numbers, failure callouts, and direct value annotations—never abstract buzzwords.
   - See [diagram-spec.md](./references/diagram-spec.md) (and the standalone `diagram` skill) for all **6 signature visual archetypes**: annotated pipelines with failure lollipops, two-tier context strip + annotated time-series charts, state-space dot-grid matrices, parallel tracks + diff zoom, nested feedback loops with dim-and-focus progression, and small-multiples sparklines / terracotta bar charts.

---

## Narrative Logic & Editorial Discipline (Anthropic Engineering Playbook)

Every generated PDF must read like a **flagship engineering monograph or first-principles research essay**—never like a bulleted cram sheet, a decorated blog post, or a vague consulting deck.

### 1. Six-Stage Narrative Arc (Follow This Flow for Any Topic)
1. **Mental Model Hook → Real Tension → Upfront Outcome (Opening)**:
   - Open with a crisp, intuitive mental model or analogy (e.g., *generator–verifier gap*, *ordered seek vs. random I/O*, *local vs. global optimum*), immediately flip it to expose the live-system tension, anchor the real-world stakes with hard numbers, and close the introduction with the exact thesis and measurable payoff.
2. **Causal Problem Escalation — Why the Obvious Fix Failed First (`01`–`02`)**:
   - Never jump straight to the final design. First explain why the legacy approach made sense originally, then show honestly why the **textbook or incremental fix broke down** (quantified costs, boundary crossings, coverage math—backed by a parallel-track or dot-grid diagram). Make the core architectural insight feel *inevitable*.
3. **Mechanism Decomposition (`02`–`03`)**:
   - Break the solution into 2–3 orthogonal mechanisms with crisp, memorable names (e.g., *Checkpointing* + *Fingerprinting*, or *Snapshot Isolation* + *Next-Key Locking*). Immediately show *how* each mechanism works using concrete illustrative examples (real byte offsets, payload fields, SQL traces, or state transitions).
4. **Unifying Systems Model + Progressive Zoom-In (`03`)**:
   - Synthesize the moving parts into a single spatial mental model (e.g., multi-timescale loops or layered pipeline). Pair key subsections with focused diagrams (reusing the same visual frame while dimming inactive parts).
5. **Honest Metrics, Messy Curves & Failure Boundaries**:
   - Show the real, unvarnished trajectory—initial low parity, intermediate dips, regressions caused by your own changes, and explicit conditions where the design fails or stops paying off. Honest engineering evidence is 10× more persuasive than cherry-picked hype.
6. **Distilled Transferable Principles (`04` Closing)**:
   - Close with 3–5 **bold run-in thesis paragraphs** (`\textbf{Verification is how you earn confidence.} ...`), each stating a crisp, falsifiable principle backed directly by concrete evidence from the preceding sections and paired with outcome charts.

### 2. Concrete Substance, Plain English & Anti-Fluff Gate
- **Ban hollow abstractions & AI buzzwords**: Never write empty filler (`delve`, `comprehensive`, `seamlessly`, `robust`, `leverage synergies`, `holistic ecosystem`, `best-in-class`). Run the **Subject-Swap Test**: if a sentence still sounds "true" after swapping out the system, company, product, or domain for a completely different one, anchor it with hard specifics or delete it.
- **Keep English simple, accurate, and readable**: Do not inflate prose with rare literary words, stiff academic phrasing, or tangled nested clauses. Use exact technical nouns paired with plain, everyday verbs and short sentences.
- **Anchor every claim**: include exact module/API/config names, real parameters & units (`16\,KB`, `TTL 30--60\,s`, `P99 180\,ms → 2\,ms`, `70% less CPU`, `1,800× traffic`), concrete bug examples, state traces, and quantitative switching thresholds.
- **Preserve 100% of hard details** from source notes or conversations—never flatten concrete numbers, named cases, scripts, or edge cases into generic summaries.
- **Zero coaching filler**: Never write `(TL;DR)`, `Read Before Deep Dive`, `Key Takeaways to Memorize`, or `A concise guide demonstrating...`. Every title, paragraph, and caption speaks directly from an expert author's voice.

---

## Assets & Structure

- LaTeX style package: [print-study.sty](./templates/print-study.sty)
- Starter `.tex` skeleton: [document-template.tex](./templates/document-template.tex) (`[study]`, pure English)
- Build & visual-QA script: [build_pdf.py](./scripts/build_pdf.py)
- Warm-stone diagram & chart spec: [diagram-spec.md](./references/diagram-spec.md)
- Component & typography reference: [typography-and-components.md](./references/typography-and-components.md)
- Reference examples:
  - [sample-study-note.tex](./examples/sample-study-note.tex) — Flagship English engineering monograph (`[study]`) with 3 warm-stone SVG figures (pipeline + failure lollipops, state-space dot-grid matrix, and two-tier context strip + annotated time-series chart)
  - [sample-en-margin.tex](./examples/sample-en-margin.tex) — English monograph in `[margin]` Tufte sidenote layout

## Layout Options

Pass options to `\usepackage[...]{print-study}`:

| Option | Purpose | When to Use |
| :--- | :--- | :--- |
| `study` *(default)* | Balanced single-column editorial layout (`164mm` body; `23mm` L/R, `20mm` T/B, `1.34` leading) | Default for monographs, research essays, architecture specs, and deep Zotero annotation |
| `compact` | Higher-density single-column layout (`176mm` body; `17mm` L/R, `18mm` T/B, `1.26` leading) | Dense technical specs and multi-table comparisons |
| `margin` | Wide-margin Tufte sidenote layout (`135mm` body + `58mm` right note column) | Monographs with explicit `\sidenote` commentary alongside prose |
| `twocol` | 2-column executive layout (`15mm` margins, `7mm` gutter) | Compact multi-topic reference briefs |

---

## End-to-End Workflow

> **Composable workflow:** Pair with `tech-narrative` (for causal structure & concrete substance) and `diagram` (for unified Warm-Stone SVG/PNG diagrams and charts) before typesetting the final English-only editorial A4 PDF below.

### Step 1: Concrete Fact Inventory & Narrative / Visual Blueprint (Before Writing `.tex`)
1. **Inventory All Concrete Details**: List every hard fact, number, threshold, named system/tool/company, bug example, config/SQL, and failure mode from the source material (translating any Chinese notes accurately into plain, clear, precise English—never over-complicated).
2. **Structure the 6-Stage Arc**: Map the material into 3–5 clear sections (`\section`), progressing from mental model & problem escalation → why naive fixes fail → mechanism decomposition → unifying systems model → honest outcomes & distilled principles.
3. **Plan 2–4 Purposeful Warm-Stone Figures**: Match each key turning point to one of the 6 archetypes in [diagram-spec.md](./references/diagram-spec.md) / `diagram`.
4. **Keep Prose Box-Free**: Do **not** wrap sections in colored boxes, KPI card strips, or shaded callouts in the default monograph style—let crisp English serif prose, bold run-in lead sentences, clean editorial lists, and warm-stone diagrams carry the visual rhythm.

### Step 2: Author Warm-Stone Storytelling SVG Diagrams & Charts
Follow `diagram` and [diagram-spec.md](./references/diagram-spec.md):
- Place standalone `.svg` files in `figures/` alongside the `.tex` file.
- Use the exact warm-stone visual system: `#E8E5DC` outer mat → `#FAF9F5` rounded inner stage (`rx="14"`) → `#EAE7DF` oatmeal sub-zones → organic muted accents (`#1B7F5C` emerald, `#B83B35`/`#C85A3E` terracotta, `#3B76B8` sky blue, `#6D4DC7` lavender).
- Keep all SVG labels in **short, crisp plain English** with real concrete examples and direct numeric callouts.
- Embed via `\studyfigure[0.97\linewidth]{figures/fig1.pdf}{English narrative caption.\label{fig:1}}` (`build_pdf.py` automatically converts `figures/*.svg` → `figures/*.pdf` via `rsvg-convert -f pdf`).

### Step 3: Write the `.tex` Document
- Follow [document-template.tex](./templates/document-template.tex) and [typography-and-components.md](./references/typography-and-components.md).
- Keep working `.tex` and `.svg` files in a temporary directory (e.g., `/tmp/print-study-<slug>/`) unless the user asks to save sources in the workspace.

### Step 4: Compile & Export Color Previews
Verify the toolchain on a new host if needed (`python3 <skill-dir>/scripts/build_pdf.py --check-env`), then build and export PNGs:

```bash
python3 <skill-dir>/scripts/build_pdf.py \
  /tmp/print-study-<slug>/monograph.tex \
  -o "./<semantic-name>.pdf" \
  --preview-dir /tmp/print-study-qa
```

### Step 5: Mandatory Visual QA & Narrative Audit Before Delivery
Always inspect **every** rendered `page-*.png` with `read_file`:
1. **Strictly English-only & plain-English gate**: Confirm zero stray Chinese characters appear in the title, headings, prose, tables, SVGs, or figure captions, AND confirm the prose uses plain, everyday English + exact technical terms (no pretentious vocabulary or tangled sentences).
2. **Concreteness & narrative logic**: Does the piece open with a real mental model and concrete stakes, explain why naive approaches fail, show real numbers/bugs, and close with falsifiable principles? Strip any hollow fluff.
3. **Annotation clarity**: Pure gallery-white canvas, crisp Charter serif prose, zero distracting boxes or heavy dark fills competing with reader highlights.
4. **Warm-stone diagram craft**: Confirm warm-stone mat (`#E8E5DC`) + cream stage (`#FAF9F5`) alignment, zero clipped or overlapping labels, generous internal padding, clean arrow routing, and high visual storytelling impact.
5. **Layout & pagination integrity**: No orphan headings, no awkward half-empty pages, no overfull lines, balanced typography, and clean `1/N` pagination.
