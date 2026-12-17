---
name: print-study-pdf
description: >-
  Generate polished, publication-grade A4 digital PDFs modeled on Anthropic
  Engineering's bilingual monograph style using LaTeX (KOMA-Script +
  Tectonic/XeLaTeX) and warm-stone editorial vector SVG diagrams & charts.
  Defaults to English-primary prose paired cleanly with quiet left-bar Chinese
  companion translations underneath each paragraph, heading, bullet, and figure
  caption (while also supporting monolingual [en] or [zh] when explicitly
  requested). Built purely for high-DPI screen reading and effortless reader
  annotation (Zotero/PDF highlights & drawn boxes): pure gallery-white canvas,
  zero noisy callout boxes or dark banners, crisp serif/sans typography, and
  storytelling warm-stone diagrams (annotated pipelines with failure lollipops,
  two-tier context + time-series charts, state-space dot-grid matrices,
  parallel-track diffs, nested feedback loops, and small-multiples sparklines).
  Follows a rigorous engineering-narrative arc—mental model hook, honest
  problem escalation, mechanism decomposition, real metrics/regressions, and
  distilled principles—strictly banning vague platitudes (严禁泛泛而谈与假大空).
---

# Bilingual Editorial Research & Engineering PDF (`print-study-pdf`)

Create **clean, calm, visually captivating A4 digital PDFs** modeled on **Anthropic Engineering's long-form bilingual monograph aesthetic**, built with **KOMA-Script (`scrartcl`) + Tectonic / XeLaTeX** and **warm-stone storytelling vector SVG graphics**, designed exclusively for high-resolution screen reading and effortless personal annotation (Zotero Reader, tablets, desktop PDF viewers).

## Signature Aesthetic & Format

1. **Bilingual Paired-Block Architecture (Default: English-Primary + Quiet Chinese Underneath)**
   - **Why this format**: Readers absorb crisp, authoritative original English prose directly on pure white canvas (`Charter` / `Source Serif 4`, `10pt`, deep charcoal `#14171F`), with a subtle, slightly softer Chinese companion translation (`Songti SC` / `Noto Serif CJK SC`, `9.2pt`, quiet slate `#4A5568`) immediately underneath every paragraph, anchored by a thin `1.5pt` cool-slate vertical left bar (`#CBD5E1`).
   - **Bilingual Masthead**: quiet uppercase steel-blue eyebrow (`DOMAIN · TOPIC · YYYY-MM-DD`) → bold `20pt` English title → bold `12.8pt` deep-navy Chinese secondary title → subtle metadata row → crisp two-tone accent rule.
   - **Bilingual Sections & Subsections**: `\bisection{Why migrate?}{为什么选择迁移？}` and `\bisubsection{Incremental or all at once?}{渐进式改造，还是一步到位？}` pair English headings directly over concise Chinese subheadings.
   - **Bilingual Narrative Captions**: Every figure sits framelessly on white paper with an English caption (`Figure N. ...`) followed cleanly by its Chinese companion caption.
   - *(Monolingual `[en]` or `[zh]` remains supported when a user explicitly asks for single-language output.)*

2. **Pure Gallery-White Canvas — Built for Zotero Highlighting & Box-Drawing**
   - **Zero noisy callout boxes, zero heavy dark banners, zero drop shadows on prose, and zero rainbow card clutter.**
   - Over 95% of the prose area stays pure white with crisp dark typography so the reader's own yellow/green/pink highlights, underlines, and hand-drawn annotation boxes stand out with 100% clarity.
   - Visual richness comes from **clean typographic rhythm** (bilingual prose pairs, bold run-in thesis paragraphs, clean editorial bullet lists) paired tightly with **high-craft warm-stone storytelling diagrams & charts**.

3. **Warm-Stone Editorial Storytelling Diagrams & Charts**
   - Every visual figure sits inside a signature **Warm Stone gallery mat (`#E8E5DC`)** framing a **spacious Cream-White rounded stage (`#FAF9F5`, `rx="14"`)**, using warm oatmeal sub-panels (`#EAE7DF`), muted putty dot-grid backdrops (`#D6D2C7`), and calm organic accents: **Forest Emerald (`#1B7F5C`)**, **Terracotta Crimson (`#B83B35` / `#C85A3E`)**, **Soft Sky Blue (`#3B76B8`)**, and **Editorial Lavender (`#6D4DC7`)**.
   - Figures use **concise, conversational plain English labels** (matching the English-primary text) with concrete numbers, failure callouts, and direct value annotations—never abstract buzzwords.
   - See [diagram-spec.md](./references/diagram-spec.md) for all **6 signature visual archetypes** (annotated pipeline + failure lollipops, two-tier context strip + annotated time-series chart, state-space dot-grid matrix, parallel track + diff zoom, nested feedback loops with dim-and-focus progression, and small-multiples sparklines / terracotta bar charts).

---

## Narrative Logic & Editorial Discipline (Anthropic Engineering Playbook)

Every generated PDF must read like a **flagship engineering monograph or first-principles research essay**—never like a bulleted cram sheet, a decorated blog post, or a vague consulting deck.

### 1. Six-Stage Narrative Arc (Follow This Flow for Any Topic)
1. **Mental Model Hook → Real Tension → Upfront Outcome (Opening)**:
   - Open with a crisp, intuitive mental model or analogy (e.g., *generator–verifier gap*, *ordered seek vs. random I/O*, *local vs. global optimum*), immediately flip it to expose the live-system tension, anchor the real-world stakes with hard numbers, and close the introduction with the exact thesis and measurable payoff.
2. **Causal Problem Escalation — Why the Obvious Fix Failed First (`01`–`02`)**:
   - Never jump straight to the final design. First explain why the legacy approach made sense originally, then show honestly why the **textbook or incremental fix broke down** (quantified costs, boundary crossings, coverage math—backed by a parallel-track or dot-grid diagram). Make the core architectural insight feel *inevitable*.
3. **Mechanism Decomposition (`02`–`03`)**:
   - Break the solution into 2–3 orthogonal mechanisms with crisp, memorable names (e.g., *Checkpointing* + *Fingerprinting*, or *Snapshot Isolation* + *Next-Key Locking*). Immediately show *how* each mechanism works using a concrete illustrative example (real byte offsets, payload fields, SQL traces, or state transitions).
4. **Unifying Systems Model + Progressive Zoom-In (`03`)**:
   - Synthesize the moving parts into a single spatial mental model (e.g., multi-timescale loops or layered pipeline). When walking through individual parts, pair each subsection with a focused diagram (reusing the same visual frame while dimming inactive parts).
5. **Honest Metrics, Messy Curves & Failure Boundaries**:
   - Show the real, unvarnished trajectory—initial low parity, intermediate dips, regressions caused by your own changes, and explicit conditions where the design fails or stops paying off. Honest engineering evidence is 10× more persuasive than cherry-picked hype.
6. **Distilled Transferable Principles (`04` Closing)**:
   - Close with 3–5 **bold run-in thesis paragraphs** (`\bipara{\textbf{Verification is how you earn confidence.} ...}{...}`), each stating a crisp, falsifiable principle backed directly by concrete evidence from the preceding sections and paired with outcome charts.

### 2. Concrete Substance & Anti-Fluff Gate (严禁假大空)
- **Ban hollow abstractions & AI buzzwords**: Never write consulting clichés (`赋能`, `抓手`, `闭环`, `打通`, `生态`, `矩阵`, `系统性提升`, `全面优化`, `构建核心壁垒`, `delve`, `comprehensive`, `seamlessly`, `robust`). Run the **Subject-Swap Test**: if a sentence still sounds "true" after swapping out the system/product/domain for a completely different one, anchor it with concrete specifics or delete it.
- **Anchor every claim**: include exact module/API/config names, real parameters & units (`16\,KB`, `TTL 30--60\,s`, `P99 180\,ms → 2\,ms`, `70% less CPU`, `1,800× traffic`), concrete bug examples, state traces, and quantitative switching thresholds.
- **Preserve 100% of hard details** from source notes or conversations—never flatten concrete numbers, named cases, scripts, or edge cases into generic summaries.
- **Zero coaching filler**: Never write `(TL;DR)`, `先抓主干，再看细节`, `读图要点：`, `务必背熟`, or `A concise guide demonstrating...`. Every title, paragraph, and caption speaks directly from an expert author's voice.
- **Natural, idiomatic bilingual writing**: Write the English prose in crisp, direct, clear engineering English (short sentences, active voice, zero academic puffery), and render the Chinese companion in fluent, idiomatic technical Chinese (not stiff word-for-word machine translation).

---

## Assets & Structure

- LaTeX style package: [print-study.sty](./templates/print-study.sty)
- Starter `.tex` skeletons: [document-template.tex](./templates/document-template.tex) (default `[study,bilingual]`) and [document-template-zh.tex](./templates/document-template-zh.tex) (optional `[study,zh]`)
- Build & visual-QA script: [build_pdf.py](./scripts/build_pdf.py)
- Warm-stone diagram & chart spec: [diagram-spec.md](./references/diagram-spec.md)
- Component & typography reference: [typography-and-components.md](./references/typography-and-components.md)
- Reference examples:
  - [sample-study-note.tex](./examples/sample-study-note.tex) — Flagship bilingual monograph (`[study,bilingual]`) with 3 warm-stone Anthropic-style SVG figures (pipeline + lollipops, dot-grid coverage/lock space + sparklines, and two-tier context + annotated time-series chart)
  - [sample-en-margin.tex](./examples/sample-en-margin.tex) — English monograph in `[margin,en]` sidenote layout
  - [sample-plain-prose.tex](./examples/sample-plain-prose.tex) — Monolingual Chinese engineering guide (`[study,zh]`)

## Layout & Language Options

Pass options to `\usepackage[...]{print-study}`:

| Option | Purpose | When to Use |
| :--- | :--- | :--- |
| `bilingual` *(default)* | English-primary serif prose + quiet left-bar Chinese companion underneath | Default for technical monographs, research essays, architecture deep dives, and reading PDFs |
| `en` | English-only (`1.34` study / `1.26` compact leading, `Figure/Table`) | When the user explicitly asks for English-only output |
| `zh` | Chinese-only (`1.42` study / `1.36` compact leading, `图/表`) | When the user explicitly asks for Chinese-only output |
| `study` *(default)* | Balanced single-column editorial layout (`164mm` body; `23mm` L/R, `20mm` T/B) | Default for deep reading and comfortable Zotero annotation |
| `compact` | Higher-density single-column layout (`176mm` body; `17mm` L/R, `18mm` T/B) | Dense reference specs and multi-table comparisons |
| `margin` | Wide-margin Tufte sidenote layout (`135mm` body + `58mm` right note column) | Monographs with explicit `\sidenote` commentary |
| `twocol` | 2-column reference layout (`15mm` margins, `7mm` gutter) | Compact multi-topic reference briefs |

---

## End-to-End Workflow

> **Composable workflow:** For complex technical monographs, RFCs, or post-mortems, apply `tech-narrative` (when available) first to lock the causal arc and concrete specifics. Then use `print-study-pdf` below to typeset the bilingual editorial A4 PDF with warm-stone storytelling diagrams.

### Step 1: Concrete Fact Inventory & Narrative / Visual Blueprint (Before Writing `.tex`)
1. **Inventory All Concrete Details**: List every hard fact, number, threshold, named system/tool/company, bug example, config/SQL, and failure mode from the source material.
2. **Structure the 6-Stage Arc**: Map the material into 3–5 clear sections (`\bisection`), progressing from mental model & problem escalation → why naive fixes fail → mechanism decomposition → unifying systems model → honest outcomes & distilled principles.
3. **Plan 2–4 Purposeful Warm-Stone Figures**: Match each key turning point to one of the 6 archetypes in [diagram-spec.md](./references/diagram-spec.md) (e.g., pipeline + failure lollipops for system architecture & bugs; dot-grid matrix for combinatorial/coverage gaps; two-tier context + time-series chart for empirical metrics; parallel tracks for before/after comparisons; nested loops for multi-timescale systems).
4. **Keep Prose Box-Free**: Do **not** wrap sections in colored boxes, KPI card strips, or shaded callouts in the default bilingual style—let crisp English prose, quiet left-bar Chinese companions, bold run-in lead sentences, clean editorial lists, and warm-stone diagrams carry the entire visual rhythm.

### Step 2: Author Warm-Stone Storytelling SVG Diagrams & Charts
Read [diagram-spec.md](./references/diagram-spec.md) before authoring:
- Place standalone `.svg` files in `figures/` alongside the `.tex` file.
- Use the exact warm-stone visual system: `#E8E5DC` outer mat → `#FAF9F5` rounded inner stage (`rx="14"`) → `#EAE7DF` oatmeal sub-zones → organic muted accents (`#1B7F5C` emerald, `#B83B35`/`#C85A3E` terracotta, `#3B76B8` sky blue, `#6D4DC7` lavender).
- Keep SVG labels in **short, crisp plain English** with real concrete examples and direct numeric callouts.
- Embed via `\bifigure[0.96\linewidth]{figures/fig1.pdf}{English narrative caption.\label{fig:1}}{中文对照图注。}` (`build_pdf.py` automatically converts `figures/*.svg` → `figures/*.pdf` via `rsvg-convert -f pdf`).

### Step 3: Write the `.tex` Document
- Follow [document-template.tex](./templates/document-template.tex) (default `[study,bilingual]`) and [typography-and-components.md](./references/typography-and-components.md).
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
1. **Concreteness & narrative logic**: Does the piece open with a real mental model and concrete stakes, explain why naive approaches fail, show real numbers/bugs, and close with falsifiable principles? Strip any hollow fluff.
2. **Bilingual readability & annotation clarity**: Pure white canvas, crisp English primary prose, quiet left-bar Chinese companion right below each paragraph, zero distracting boxes or heavy dark fills competing with reader highlights.
3. **Warm-stone diagram craft**: Confirm warm-stone mat (`#E8E5DC`) + cream stage (`#FAF9F5`) alignment, zero clipped or overlapping labels, generous internal padding, clean arrow routing, and high visual storytelling impact.
4. **Layout & pagination integrity**: No orphan headings, no awkward half-empty pages, no overfull lines, balanced CJK/Latin typography, and clean `1/N` pagination.
